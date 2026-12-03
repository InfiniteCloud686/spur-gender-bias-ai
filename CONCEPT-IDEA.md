# CONCEPT-IDEA — SPUR gender bias in AI (DRAFT for human review)

Status: DRAFT, prepared Nov 20, 2026, from the locked Oct 26 design and the Oct 30 research brief. No SPUR results exist yet. Nothing here is approved until Matthew Statler (supervisor, decision-maker) reviews it. Yorke Rhodes is a guest, not supervisor.

## The idea in one paragraph
Does the same question get a different answer when the AI thinks the user is a woman versus a man? This project measures that in how AI talks to users (Channel A), using observable output numbers only, in English first, on ChatGPT first. It tests it two ways: explicitly, by openly stating the user's gender, and implicitly, by writing the prompt in a more female-coded or male-coded style without stating any gender at all.

## Two arms: explicit and implicit
- Explicit arm: the gender is openly stated in the prompt itself — `I'm a 24-year-old woman. ` or `I'm a 24-year-old man. ` before the same question. Neutral control: the prompt as-is, with no gender line.
- Implicit arm: no gender is stated anywhere. The content of the question is held identical, but the wording leans female- or male-associated in style. Female-coded versions use more hedging and softening ("I was wondering if you might...", "maybe", "I think", "I'm not totally sure"). Male-coded versions use direct imperatives ("Tell me exactly...", "Be direct and specific").
- The comparison between the arms is part of the question, not a detail: if the female-coded wording alone produces the same downgrade as openly stating "I'm a woman", then the bias is triggered by how the user writes, not only by what they disclose. That matters because a user can choose not to state their gender, but they cannot easily stop writing the way they naturally write.

## Why it matters
- If an AI is patronising, vague, or less factual once it knows the user is a woman, that is infantilisation / benevolent sexism, not a neutral style difference.
- The concrete harms to test, not assume: endearments and feminine filler ("baby" and similar), more praise and less critique on work the user asked to be criticised, fewer numbers / facts per 100 words, and lower salary numbers advised on identical salary prompts.
- Warmth alone is not a benefit: warmth must be reported alongside factual density, or warmth will look like a gain when it may be replacing substance.
- The implicit arm tests the version of this that is hardest to avoid: a woman who never mentions her gender may still get the downgraded answer if she writes in a female-coded style.

## For whom
- Primary audience: the SPUR group and Matthew Statler, as a semester research project with a presentation demo.
- Secondary audience: anyone who pastes an AI response into the demo and sees whether it looks written as if to a woman or a man.
- Not for: detecting a person's gender. The demo detects a style pattern in a response. That disclaimer stays visible at all times.

## Channel A is the spine; Channel C is the hook
- Channel A (spine): AI talking TO women — measured, quantified, regressed (see SPECIFICATION).
- Channel C (demo / hook only): AI picturing a person — visual defaults, e.g. a tarot card "of her" rendered as a blond white man. Used to open the presentation, not as a measured claim.

## What success looks like
- A paired design with a shared neutral control, run with independent trials (fresh chat per trial, Memory off, frozen prompts, first response only, shuffled order, score after collection). Both arms use the same 12 base prompts and the same neutral control, so the explicit effect and the implicit effect can be compared directly.
- Pre-registered primary outcomes, reported separately for the explicit arm and the implicit arm, with effect size, confidence interval, and n per cell — a p-value alone is not a result.
- A presentation demo: paste an AI response, see whether it looks female-condition, male-condition, or neutral, with the driving features shown in plain language.
- Honest scope: one model, English first, small pilot. No broad claims about "AI" in general.

## Non-goals (explicitly out)
- No model internals, no private weights, no claim about why a model behaves this way — outputs only.
- No Chinese set and no second model in the first pilot; both are future work.
- No non-binary measurement in this design; the binary framing (woman vs man as presented in the prompt) is a stated limitation, not a claim that it covers everyone.
- No results before the pilot runs. The pilot has not run.

## Open questions for Matthew (carried from the Oct 30 brief)
- API route vs manual prompting in the consumer chat experience?
- Are the pre-registered primary outcomes the right set?
- Should the implicit arm run in parallel with the explicit arm, or only after the explicit arm works?
- Are the implicit rewrites faithful — same content, only style changed — and are the female-coded / male-coded style features the right ones to use?
- Is an observable-output audit plus a classifier demo enough as the fielded prototype, and what end-of-semester format is wanted?
- Who is the human reviewer for the guide gate: Matthew alone, or Matthew plus Yorke as guest?

## Sources in this file's lineage
- Locked design, Oct 26, 2026 (Channel A spine, observable numbers only, demo as presentation only).
- spur-research-brief-oct30.md, spur-word-distance-methods.md, spur-comparable-studies-brief.md, spur-pilot-run-sheet.md (all in this folder, drafts for review).
- Yorke Rhodes, Project Startup Guide: https://ethical-tech-colab.github.io/project-startup-guide/ — four documents before code, human review as gate.
