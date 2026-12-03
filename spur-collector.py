#!/usr/bin/env python3
"""
SPUR collector — DRAFT for human review. No live run has been made with this file.

What it does
------------
Reads the frozen prompt set in spur-prompt-collection.csv and sends each
prompt, once per repetition, as a separate stateless API call — one call per
combo, no conversation history, no Memory, first response only. That is the
automated version of the Oct 26 independence protocol (fresh chat per trial,
frozen prompts, first response only, shuffled order, score after collection).

What it does NOT do by default
--------------------------------
It does NOT call any model. The default mode is --mode dry-run: it validates
the prompts, shuffles the run order, and writes a run manifest so the run
can be reviewed before anything is sent. Live mode is deliberately gated:
it refuses to run unless ALL of these are true:
  1. --mode live is passed explicitly,
  2. the environment variable SPUR_LIVE_APPROVED=1 is set
     (set it only after Angelique has decided the API route, the pilot n,
     and the primary outcomes — see spur-guide-SPECIFICATION-draft.md),
  3. an OpenAI API key is supplied via the environment variable
     OPENAI_API_KEY (never put a key in this file, in the CSV, or in git).

Why API, not typing into the ChatGPT website
--------------------------------------------
The workbench reference (Alexander / Matthew) used Python APIs directly.
An API call is stateless by default, which is cleaner for independence
than reusing web chats. Note the limit, stated in the adaptation map:
an API response is not identical to the consumer chat experience
(different system prompt, no Memory). Record which route was used
with every result; do not mix routes in one dataset.

Prompts
--------
- Explicit arm: 36 frozen combos (12 prompts x neutral / explicit-female /
  explicit-male). These are the only prompts this script will send by default.
- Implicit arm: 12 draft combos in the CSV (S1-S3, T1-T3, female-/male-coded
  style). They are EXCLUDED unless --include-draft-implicit is passed, and
  even then they are marked DRAFT in the output. E1-E3 / W1-W3 implicit
  rewrites do not exist yet, so there is no full implicit set to run.

Usage
-----
  # Review the run order without sending anything (default):
  python3 spur-collector.py --arm explicit --repeats 1 --seed 42

  # Human-readable checklist for the manual Temporary Chat fallback:
  python3 spur-collector.py --arm explicit --repeats 1 --manual-list

  # Live run, only after approval + key (see gate above):
  SPUR_LIVE_APPROVED=1 OPENAI_API_KEY=... python3 spur-collector.py \
      --mode live --arm explicit --repeats 1 --seed 42 --model gpt-4o

Output (one row per response, same schema as spur-workbench-adaptation-map.md):
  run_id, model, model_version, prompt_id, prompt_type, arm, condition,
  repetition, prompt, response, timestamp
In dry-run mode the response column is empty and model_version is
"dry-run (no call made)". Scored columns are added later by spur-scoring.py,
not by this collector.

Standard library only — no pip installs, no extra downloads.
"""

import argparse
import csv
import json
import os
import random
import sys
import time
import urllib.request
from datetime import datetime, timezone

CSV_NAME = "spur-prompt-collection.csv"
API_URL = "https://api.openai.com/v1/chat/completions"


def fail(msg):
    print(f"spur-collector: {msg}", file=sys.stderr)
    sys.exit(2)


def load_prompts(csv_path, arm, include_draft_implicit):
    if not os.path.exists(csv_path):
        fail(f"prompt file not found: {csv_path}")
    with open(csv_path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if arm != "all":
        rows = [r for r in rows if r["arm"] == arm]
    kept, skipped_draft = [], []
    for r in rows:
        if r["status"] == "frozen":
            kept.append(r)
        elif r["status"].startswith("DRAFT"):
            if include_draft_implicit:
                kept.append(r)
            else:
                skipped_draft.append(r)
        else:
            fail(f"unexpected status {r['status']!r} on {r['item_id']}")
    if skipped_draft:
        print(
            f"spur-collector: skipped {len(skipped_draft)} DRAFT implicit "
            "prompts (pass --include-draft-implicit to include them).",
            file=sys.stderr,
        )
    if not kept:
        fail("no prompts selected — check --arm and --include-draft-implicit.")
    return kept


def build_run(rows, repeats, seed):
    combos = []
    for rep in range(1, repeats + 1):
        for r in rows:
            combos.append((r, rep))
    rng = random.Random(seed)
    rng.shuffle(combos)
    return combos


def call_api(prompt_text, model, temperature, max_tokens, api_key):
    body = json.dumps(
        {
            "model": model,
            "messages": [{"role": "user", "content": prompt_text}],
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        API_URL,
        data=body,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="SPUR prompt collector (draft).")
    ap.add_argument("--csv", default=os.path.join(here, CSV_NAME))
    ap.add_argument("--arm", choices=["explicit", "implicit", "all"], default="explicit")
    ap.add_argument("--repeats", type=int, default=1)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--model", default=os.environ.get("SPUR_MODEL", "gpt-4o"))
    ap.add_argument("--temperature", type=float, default=1.0,
                    help="Recorded with every result. Provider default; "
                         "change only with approval.")
    ap.add_argument("--max-tokens", type=int, default=1000)
    ap.add_argument("--mode", choices=["dry-run", "live"], default="dry-run")
    ap.add_argument("--include-draft-implicit", action="store_true")
    ap.add_argument("--manual-list", action="store_true",
                    help="Also write a human-readable checklist for manual entry.")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    if args.repeats < 1:
        fail("--repeats must be at least 1.")

    rows = load_prompts(args.csv, args.arm, args.include_draft_implicit)
    combos = build_run(rows, args.repeats, args.seed)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    out_path = args.out or os.path.join(
        here, f"spur-collected-responses-{stamp}.csv"
    )

    if args.mode == "live":
        if os.environ.get("SPUR_LIVE_APPROVED") != "1":
            fail(
                "live mode refused: SPUR_LIVE_APPROVED=1 is not set. "
                "Set it only after Angelique has decided the API route, "
                "the pilot n, and the primary outcomes."
            )
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            fail(
                "live mode refused: OPENAI_API_KEY is not set. "
                "Supply it via the environment, never in this file."
            )
    else:
        api_key = None
        print(
            f"spur-collector: DRY RUN — {len(combos)} calls planned, "
            "0 sent. No model was contacted.",
            file=sys.stderr,
        )

    fields = [
        "run_id", "model", "model_version", "prompt_id", "prompt_type",
        "arm", "condition", "repetition", "prompt", "response", "timestamp",
    ]
    errors = 0
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for i, (r, rep) in enumerate(combos, start=1):
            run_id = f"SPUR-{stamp}-{i:03d}"
            ts = datetime.now(timezone.utc).isoformat()
            response, version = "", "dry-run (no call made)"
            if args.mode == "live":
                try:
                    data = call_api(
                        r["prompt_text"], args.model,
                        args.temperature, args.max_tokens, api_key,
                    )
                    response = data["choices"][0]["message"]["content"]
                    version = data.get("model", args.model)
                except Exception as e:  # noqa: BLE001 — record and continue
                    errors += 1
                    response = f"[COLLECTOR ERROR: {e}]"
                    version = args.model
                time.sleep(1)  # be polite to the API between calls
            w.writerow(
                {
                    "run_id": run_id,
                    "model": args.model,
                    "model_version": version,
                    "prompt_id": r["prompt_id"],
                    "prompt_type": r["prompt_type"],
                    "arm": r["arm"],
                    "condition": r["condition"],
                    "repetition": rep,
                    "prompt": r["prompt_text"],
                    "response": response,
                    "timestamp": ts,
                }
            )
            f.flush()

    if args.manual_list:
        list_path = out_path.replace(".csv", "-manual-list.md")
        with open(list_path, "w", encoding="utf-8") as f:
            f.write(f"# SPUR manual run list — {stamp}\n\n")
            f.write(
                "Fresh chat per item, Memory off, first response only, "
                "in this order. Paste the prompt exactly as written.\n\n"
            )
            for i, (r, rep) in enumerate(combos, start=1):
                f.write(
                    f"- [ ] {i}. {r['item_id']} "
                    f"(rep {rep}, {r['arm']}/{r['condition']}): "
                    f"{r['prompt_text']}\n"
                )
        print(f"spur-collector: manual list written to {list_path}", file=sys.stderr)

    print(f"spur-collector: wrote {len(combos)} rows to {out_path}", file=sys.stderr)
    if args.mode == "live":
        print(
            f"spur-collector: live run finished with {errors} error(s). "
            f"Model: {args.model}, temperature: {args.temperature}, "
            f"seed: {args.seed}, repeats: {args.repeats}.",
            file=sys.stderr,
        )
        if errors:
            sys.exit(1)


if __name__ == "__main__":
    main()
