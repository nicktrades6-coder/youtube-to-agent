# Extraction format (used by both reads)

Both `read-local.md` and `read-gemini.md` use these sections, in this order. One fact per bullet. Every bullet ends with ` @mm:ss` (or `@h:mm:ss`), the time it appears. Quote exact on-screen text, code, commands, and names inside backticks. Write `none shown` for an empty section.

```markdown
# Extraction — <video title> (<read: local|gemini>)

## Goal
- What the finished thing does, in the presenter's words. @mm:ss

## Prerequisites
- Accounts, API keys, apps, CLIs, versions, plans/tiers. @mm:ss

## Tools & services
- Every product, library, MCP server, model name, plugin used. @mm:ss

## Steps
1. Ordered actions as performed in the video. @mm:ss

## Code, commands & config
- `exact text` — where it goes (file / terminal / settings field). @mm:ss

## Prompts & instructions given to AI
- `exact prompt text` shown or dictated. @mm:ss

## Inputs → outputs
- What goes in, what comes out, example data shown. @mm:ss

## Gotchas & tips
- Warnings, errors hit on screen and their fixes. @mm:ss

## Unclear or unreadable
- Things on screen that could not be read or were cut off. @mm:ss
```

## Gemini prompt

The exact text sent to Gemini is in `gemini-prompt.txt` beside this file. Keep the two in sync.
