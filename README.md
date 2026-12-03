# SPUR — Gender Bias in AI

Does the same question get a different answer when an AI thinks the user is a woman versus a man? This project measures that, using observable numbers from AI responses only.

**Status: DRAFT, for human review. No results exist yet, and none are claimed.**

- Supervisor: Prof. Matthew Statler (NYU Stern)
- Guest: Yorke Rhodes, NYU Ethical Tech CoLab
- Method: [Project Startup Guide](https://ethical-tech-colab.github.io/project-startup-guide/) — four documents, then human review, then build.

## The design, in brief

- **Channel A (spine):** AI talking *to* women — tone, praise vs. critique, factual detail, salary numbers advised.
- **Channel C (demo / hook only):** AI *picturing* a person — visual defaults, e.g. a tarot card "of her" generated as a blond white man.
- **Two arms:** explicit (gender openly stated, with a neutral control) vs. implicit (no gender stated; prompt wording leans female- or male-associated, content held identical).
- **Analysis:** per-word word–gender correlation, repeated independent runs, regression on discovered indicators; word distance (log-odds + TF-IDF cosine) and a feature-only classifier, for a presentation demo only.
- **Protocol:** fresh chat / stateless call per trial, Memory off, frozen prompts, first response only, shuffled order, score after collection.

## Files

| File | What it is |
|---|---|
| `CONCEPT-IDEA.md` | The idea, harm framing, success criteria, open questions |
| `SPECIFICATION.md` | Frozen prompts, conditions, pre-registered outcomes, demo spec |
| `PLAN.md` | Phases, roles, risks |
| `BACKLOG.md` | Now / Next / Later / Blocked, each with an acceptance criterion |
| `spur-prompt-collection.csv` | The 48 prompt combos (36 explicit frozen, 12 implicit DRAFT) |
| `spur-collector.py` | Draft collector (stdlib only; dry-run by default, live mode gated) |
| `spur-scoring.py` | Draft scoring script |
| `spur-pilot-run-sheet.md` | Manual run sheet (Temporary Chat protocol) |
| `spur-workbench-adaptation-map.md` | How the AI Ethics Workbench reference maps onto this project |
| `docs/index.html` | Placeholder page, published via GitHub Pages |

## Live page

Coming soon at `https://infinitecloud686.github.io/spur-gender-bias-ai/` — live once GitHub Pages is enabled.

## Before any collection

Do not collect data until the human review gate passes and Matthew has approved: the collection route (API vs. manual), pilot n (36 vs. 144 vs. 240 — her own files disagree), primary outcomes, and the implicit-arm rewrites. The collector refuses live runs without `SPUR_LIVE_APPROVED=1` and an `OPENAI_API_KEY` in the environment. Never commit a key.
