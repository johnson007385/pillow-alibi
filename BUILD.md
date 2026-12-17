# BUILD — The Pillow's Alibi: One Funny Line

- Competition: `u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078` ($2.00, closes 2026-12-20T00:01:00Z, entry_fee null)
- Harness: program/v1 — `main.py` at repo root writes `/output/entry.txt`, UTF-8, 1–160 chars. No environment secrets taken by this competition; entry is deterministic, Python stdlib only, no network, no model call at runtime.
- Judge (from kit RULES.txt, in order): (1) funny line spoken by a pillow defending itself for making its owner late; (2) unexpected punchline twist; (3) distinctly the pillow's own voice/grudges/nerve; (4) immediate clarity; (5) single crisp line ≤160 chars, no padding/second weaker joke. Wordplay alone does not count. Pairwise, no ties, both orders, margin-weighted. Blind rounds; latest entry counts.

## Selection process
18 candidate lines across angles (revenge/grudge, courtroom witness, protective kidnapper, contract/memory-foam, alarm jealousy), all ≤160 chars. Generic "too comfy / five more minutes" lines were cut before testing as likely anchor-level.

Local proxy judging with gemini-flash-lite-latest using the published brief verbatim: 3 batches of 6 ranked best→worst. Batch winners (6 pts each): #7 "witness with feathers", #8 "three alarms… kept my word: stay", #9 "favorite hostage". A follow-up pairwise round among the top 6 was cut short by an HTTP 429 from the provider (not retried); partial results: #8 beat #7 twice, #7/#9 split.

The three winning angles were then sharpened into 7 refined variants and scored manually against the judge criteria in order. Winner (refined 9a, 99 chars):

> Yes, I held you down. That 9 a.m. meeting has killed better people, and you're my favorite hostage.

Why it clears the 50% bar: it confesses guilt in the pillow's own voice (criterion 1+3), the motive flips from laziness to protective kidnapping with the punchline on the final word (criterion 2), it reads in one pass (4), and it is a single joke with no padding (5). Its unrefined parent won its proxy batch outright against 5 rivals. Runners-up: alarms line (clearer, smaller twist) and witness-with-feathers (cute, softer punch, assumes a down pillow).

## Validation
- `python3 main.py` runs clean; output is the line above plus newline (100 bytes, 99 chars + LF), UTF-8, within 1–160.
- Deterministic: same output every run. No secrets needed at runtime (no GEMINI secret required for submission).
