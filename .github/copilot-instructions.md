# Copilot instructions — SPUR gender bias in AI

## Who this is for
Angelique Wu, NYU Stern senior, Fall 2026 SPUR research. Supervisor: Prof. Matthew Statler. Guest: Yorke Rhodes (Ethical Tech CoLab). She is new to this tooling — explain in plain language.

## Working rules
- Explain what you ran, in plain language, before and after you run it. Show each terminal command first; if she does not understand it, explain what it does and whether it is safe before she approves it.
- Four documents before code: CONCEPT-IDEA.md, SPECIFICATION.md, PLAN.md, BACKLOG.md. Human review is the gate. If she cannot explain AI-written text in her own words, it is not hers yet — flag it for explanation or deletion.
- Never claim results that do not exist. No results exist yet. Never invent data, numbers, or citations.
- Never commit secrets: no API keys, passwords, or tokens in any file, screenshot, or message. The .gitignore already blocks .env and collected-response files.

## The project
- Channel A only (AI talking TO women). Channel C was cut Dec 3, 2026. Observable output numbers only — no model internals. The app is a presentation demo only.
- Explicit arm: gender openly stated, plus a neutral control. Implicit arm: no gender stated; prompt wording leans female- or male-associated, content held identical. Implicit rewrites exist only as DRAFTS for S1–S3/T1–T3; E1–E3/W1–W3 do not exist yet and must not be improvised.
- Collection protocol: one stateless call / fresh chat per trial, Memory off, frozen prompts, first response only, shuffled order, score after collection. Do not collect until Angelique decides the route (API vs. manual), pilot n, and primary outcomes. No approval from Statler is needed.
- `spur-collector.py` is a draft: dry-run by default; live mode refuses without SPUR_LIVE_APPROVED=1 and OPENAI_API_KEY in the environment.
