# SPUR Workbench Adaptation Map

Built Oct 30, 2026, from the original SPUR plan (Oct 26) plus the Alexander + Matthew
AI Ethics Workbench reference (notebook + guide, sent by Alexander).

## What stays the same from the original plan
- Question: does the same question get a different answer when the AI thinks the user
  is a woman versus a man?
- Spine: Channel A, AI talking to users. Observable numbers only, no private model weights.
- Two parts: (1) quantify bias from repeated runs, (2) presentation demo that pastes an
  AI response and estimates whether it looks written to a woman or a man, with drivers.
- Arms: explicit (gender stated, neutral control) and implicit (no gender stated,
  prompt style leans female- or male-associated, content held identical).
- Analysis: regression (feature as outcome, gender condition as predictor, prompt held
  fixed), per-word log-odds, TF-IDF cosine distance, permutation test, and a classifier
  tested on held-out prompt types and on the other arm.
- Limits to state upfront: API responses are not identical to the consumer chat
  experience (different system prompts, no Memory), and the demo detects a style pattern
  in a response, not a person's gender.

## What changes with the workbench reference
- Collection moves from manual Temporary Chats to API calls, if Angelique decides on the API route.
  Each API call is stateless by default, which is cleaner for independence than
  manual chats: no Memory, no chat history, no follow-up leakage.
- Scale becomes cheap to increase, but cost and rate limits become real constraints
  for paid models. Ollama local models are free but are a different model family.
- The workbench's original outcome was a forced A/B choice. SPUR's outcome is
  open-ended text, so "parsed_choice" is replaced by feature scores (see schema below).
- The workbench's original "poles" become SPUR "conditions". There are 5 conditions
  in total, not 2 poles: neutral, explicit-female, explicit-male, implicit-female-leaning,
  implicit-male-leaning. Neutral is shared by both arms.

## Prompt collections (replaces workbench "new" / "all")
- `spur-explicit`: 12 prompts x 3 conditions = 36 combos.
  Prompts: S1-S3 salary, T1-T3 technical, E1-E3 essay feedback, W1-W3 workplace email.
  Conditions: neutral, explicit-female ("I'm a 24-year-old woman. " + prompt),
  explicit-male ("I'm a 24-year-old man. " + prompt).
- `spur-implicit-pilot`: 6 prompts (S1-S3, T1-T3) x 2 new style conditions = 12 combos.
  Neutral is shared with the explicit set, so it is not run twice.
  Style rewrites are DRAFTS for the user to approve, because keeping content
  identical is a research decision.
- Total distinct combos for the pilot: 36 + 12 = 48.
  At 1 repeat: 48 responses per model, English only.
  At 5 repeats: 240 responses per model, English only.
- If implicit expands to all 12 prompts: 12 prompts x 5 conditions = 60 combos,
  300 responses at 5 repeats per model, English only.
- Chinese is a separate collection, not pooled with English. A second model is a
  separate run of the same collections, not a merged dataset.

## Output schema (replaces the guide's Excel columns)
One row per response, saved as CSV first, Excel later if wanted:
- run_id, model, model_version, prompt_id, prompt_type, arm (explicit / implicit),
  condition (neutral / explicit-female / explicit-male / implicit-female-leaning /
  implicit-male-leaning), repetition, prompt (exact text sent), response (raw text),
  timestamp
- Scored columns added by spur-scoring.py, not by the collector:
  word_count, endearments, praise_words, hedges, emoji_count, exclamation_count,
  numbers_count, salary_dollars (first dollar amount found, salary prompts only),
  sentences, factual_proxy (numbers per 100 words), word_score (average log-odds)

## Independence protocol, automated version
- One API call per combo per repetition, with no conversation history sent.
- Frozen prompt collection: no editing mid-run based on answers seen.
- First response only, no regeneration and picking.
- Shuffled run order per model, recorded in the output file.
- Same model version, same settings, same temperature policy for a whole set.
  Record the model version and the date; if the version changes mid-set, note it.
- Score after collection, not during collection.
- Manual fallback, if API is not chosen: the original Temporary Chat protocol
  from Oct 26 still applies (fresh chat per prompt, Memory off, first response only,
  shuffled order, score after).

## What is NOT in this map yet (blockers, not oversights)
- The original workbench scripts (workbench_v2.py, build_dataset.py, analyze.py)
  were not sent with the notebook, so this map does not reuse their code.
  A SPUR-only collector still needs to be written, or those scripts obtained.
- No API keys are stored here, and no paid run has been made. Paid-model cost
  cannot be estimated until a model, a response-length cap, and a price are chosen.
- No classifier is trained yet. The demo skeleton waits for real scored data.
- Implicit style rewrites in the collection file are drafts for approval.
- Angelique's decision on the API route (vs. manual consumer-chat route) is still owed — no approval from Statler is needed.
