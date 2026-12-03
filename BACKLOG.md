# BACKLOG — SPUR gender bias in AI (DRAFT for human review)

Status: DRAFT, prepared Nov 20, 2026. Guide order: Now / Next / Later / Blocked. One item at a time; each item needs its acceptance criterion met before it counts as done.

## Now
1. **Read these four drafts and mark them yours or not.** Acceptance: Angelique can explain each paragraph in her own words; anything she cannot explain is flagged for explanation or deletion. (Guide rule.)
2. **Approve or edit the reply-all to Matthew's Nov 16 thread.** Acceptance: her yes on the draft text (three Oct 30 briefs as attachments, Nov 6 miss folded in). The standalone Nov 7 apology stays unsent.
3. **Settle the pilot n.** Acceptance: one number decided by Angelique — 36-response minimal run, 144-response full design, or 240 at 5 repeats (see SPECIFICATION note; the drafts disagree). Do not collect until settled.
4. **Decide API vs manual collection.** Acceptance: a named route decided by Angelique, with the consumer-chat vs API difference stated for any result from it.
5. **Review the implicit rewrites that exist, and write the ones that don't.** Acceptance: S1–S3 / T1–T3 drafts in spur-prompt-collection.csv checked (same content, style only) and either approved or fixed; E1–E3 / W1–W3 rewrites written in the same style and marked DRAFT for approval. No implicit run until this is done.

## Next (after the Now gate)
6. **Approve the implicit-arm rewrites.** Acceptance: all 12 rewrites written, approved, frozen — never improvised during collection.
7. **Build or obtain a collector.** Acceptance: a SPUR-only collector that follows the run-sheet protocol, or Alexander's scripts obtained. Note: Alexander's original workbench scripts were not included, so this is not "run the workbench". Update Nov 21: draft collector exists as spur-collector.py (stdlib only, reads spur-prompt-collection.csv, shuffled order, dry-run tested on the 36 explicit combos, 0 calls sent). Live mode is gated in the code — it refuses without SPUR_LIVE_APPROVED=1 and OPENAI_API_KEY, so it is not "done" until the human review gate passes and Angelique approves the API route.
8. **Run the explicit-arm pilot (English, 1 model).** Acceptance: all responses saved and labelled, protocol followed (fresh chat per trial, Memory off, shuffled order).
9. **Hand-score 20–30 responses.** Acceptance: hand-checked sample done before any AI-assisted scoring is trusted.
10. **Compute word distance + regressions.** Acceptance: log-odds + TF-IDF cosine, permutation test on every distance, pre-registered outcomes reported with effect, CI, and n per cell, separately for the explicit and implicit arms.
11. **Train and evaluate the feature-only classifier.** Acceptance: all four evaluation tests run (held-out prompt types, held-out prompts, cross-arm, neutral sanity check), bad signs checked.

## Later
- Run the implicit-arm pilot on all 12 prompts (after the explicit arm works and rewrites are approved).
- No Chinese set (cut Dec 3, 2026).
- Second model (add a model fixed effect; do not pool models without it).
- Public site version of the demo.

## Blocked
- Real data collection — needs Angelique's decision on route + outcomes + pilot n.
- Implicit-arm collection — needs approved rewrites.
- Classifier training — needs real scored data (none exists yet).
- Demo build — needs a trained classifier; presentation demo only.
- Final citation of comparable-studies numbers — some were not opened in full; re-check against full papers first.

## Done already (do not redo)
- Locked design (Oct 26); comparable-studies brief, word-distance methods note, Oct 30 research brief; pilot run sheet + prompt collection (12 prompts, 3 conditions); scoring script draft (spur-scoring.py — verify before use).
