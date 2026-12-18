# spec.md format

```markdown
# Agent spec — <name for the agent>

Source: <URL>  ·  Video title: <title>  ·  Reads: local + gemini (or: local only / gemini only)
Goal (user): <GOAL or "reproduce the tutorial">

## Goal
[CONFIRMED] Summarizes a YouTube channel's new uploads into a daily email. @0:12

## Prerequisites
[CONFIRMED] Needs a `YOUTUBE_API_KEY`. @1:05
[SINGLE:gemini] Uses Claude Code v2 or later. @0:48

## Tools & services
...

## Steps
[CONFIRMED] 1. Create folder `.claude/skills/digest/`. @2:10
[CONFLICT] 2. Install command — local: `pip install yt-dlp` @2:31 | gemini: `pipx install yt-dlp` @2:30

## Code, commands & config
## Prompts & instructions given to AI
## Inputs → outputs
## Gotchas & tips

## Open gaps
[GAP] Video never shows where the email credentials are stored.
```

Rules checked by `scripts/check_spec.py`:
- Every non-blank line after the first `## ` heading, other than headings, starts with one of: `[CONFIRMED]`, `[SINGLE:local]`, `[SINGLE:gemini]`, `[CONFLICT]`, `[GAP]`, `[RESOLVED]`. Continuation lines may be indented two or more spaces (e.g. code blocks under an item) and are not checked.
- A `[CONFLICT]` line must contain both `local:` and `gemini:`.
- After review, no `[CONFLICT]` or `[GAP]` may remain (use `--allow-open` to validate a draft before review).

# method.md (niche mode)

Same sections as spec.md, plus a `## Creators` section at the top listing each creator, video, and link. Labels:

```markdown
## Steps
[CONSENSUS 4/5] Research the prospect before writing. — A @12:00, B @3:10, C @40:02, D @7:45
[UNIQUE:Creator E] Send on Tuesday mornings. — E @22:10
[DISAGREE] Email length — A: under 75 words @14:00 | C: 150–200 words @41:30
[GAP] No creator covers deliverability setup.
```

`check_spec.py` accepts these labels too: `CONSENSUS k/N` needs 2 ≤ k ≤ N, and `DISAGREE` must list each version separated by ` | `. `DISAGREE` and `GAP` count as unresolved until they're rewritten as `[RESOLVED]`.
