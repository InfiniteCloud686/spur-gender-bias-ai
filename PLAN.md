# PLAN — SPUR gender bias in AI (DRAFT for human review)

Status: DRAFT, prepared Nov 20, 2026. No SPUR results exist yet. Follows Yorke Rhodes' Project Startup Guide: four documents, then human review, then build — one backlog item at a time.

## Phase 0 — Documents and gate (now)
- [x] CONCEPT-IDEA draft (this set)
- [x] SPECIFICATION draft (this set)
- [x] PLAN draft (this file)
- [x] BACKLOG draft (companion file)
- [ ] Human review: Angelique reads every paragraph; if she cannot explain it in her own words, it is not hers yet — explain or delete. This includes the explicit vs implicit definitions and the implicit style features in SPECIFICATION.
- [ ] Angelique's decisions: collection route, primary outcomes, implicit rewrites, pilot n (see SPECIFICATION note on 36 vs 144 vs 240). No approval from Statler is needed — this is a very independent project.
- [ ] Implicit rewrites: review the S1–S3 / T1–T3 drafts in spur-prompt-collection.csv (content identical, style only?), and write the missing E1–E3 / W1–W3 rewrites in the same style. No implicit run until all rewrites used are written and approved.
- [ ] Reply-all to Matthew's Nov 16 thread (draft already prepared, awaiting her approval; three Oct 30 briefs as attachments, Nov 6 show-and-tell miss folded in) — this is a status update, not an approval request. One or two more meetings after Thanksgiving to be scheduled; no date yet.

## Phase 1 — Pilot collection (after Phase 0 gate)
- English only, one model (ChatGPT first), explicit arm only.
- Minimal run: 36 responses (~1 hour per the run sheet). Full pilot scope only once Angelique settles the n question.
- Protocol: fresh chat per trial, Memory off, frozen prompts, first response only, shuffled order, save all responses labelled, score after collection.
- Hand-score 20–30 responses first and hand-check a sample before trusting any AI-assisted scoring.

## Phase 2 — Scoring and word distance
- Score with spur-scoring.py (existing draft script in this folder — verify before use, do not assume it runs as-is).
- Per-word log-odds + TF-IDF cosine distance, permutation test on every distance.
- Regressions on the pre-registered primary outcomes only; everything else labelled exploratory.

## Phase 3 — Classifier and demo (presentation only)
- Train feature-only classifier first (primary); feature-plus-word second, checked for prompt-content leakage.
- Run the four evaluation tests in SPECIFICATION order; stop and fix the split on any bad sign.
- Build the demo as a presentation demo only: paste screen, result screen, always-visible disclaimer, no storage of pasted text.
- Do NOT build the demo before the pilot data exists — there is nothing to train it on yet.

## Phase 4 — Implicit arm (separate, later, but part of the design from the start)
- Only after the explicit arm works AND Angelique approves the implicit rewrites.
- Rewrites must be written and approved first; never improvised during collection.
- Same 12 base prompts, same neutral control as the explicit arm, so the two effects are directly comparable. Report explicit and implicit effects side by side.
- Cross-arm test (train explicit, test implicit) is the point of this phase: does a classifier trained on stated-gender responses also detect the coded-style responses?

## Later (not this semester's core)
- Chinese set (second session in the run sheet), second model, public site version of the demo.
- Expand implicit arm to all 12 prompts.

## Roles
- Angelique: collects, manually hand-checks a sample, writes the interpretation.
- Muse: builds the scoring rubric and script, computes averages and regressions, scaffolds the demo, supplies tables and charts. Does not run model chats as her, attend meetings, claim results before data exists, or write her conclusions.
- Matthew Statler: supervisor (not an approver — Angelique decides).
- Yorke Rhodes: guest; Project Startup Guide is the method base.
- Alexander: sent the AI Ethics Workbench notebook + guide as a prompting-automation reference. The underlying scripts were not included, so the workbench cannot be run as-is; a SPUR-only collector is a backlog item.

## Risks to watch
- Do not collect real data until Angelique has decided the route, outcomes, rewrites, and pilot n.
- Model version drift mid-collection — freeze the version or restart the set.
- Small-n overclaiming — report model, version, date, language, n per cell with every result.
- The Nov 6 show-and-tell was missed; the reply-all draft carries that apology in her framing so the standalone Nov 7 apology stays unsent (no double apology).
