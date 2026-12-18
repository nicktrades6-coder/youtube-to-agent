# youtube-to-agent

Turn any YouTube tutorial — or the best long-form teaching in a whole niche — into a working Claude Code agent.

**Two modes**
- **Single video:** give it a link.
- **Niche:** name a niche or method; it picks 3–8 credible creators (quick or extensive research), studies their hour-long workshops, masterclasses, webinars, full courses and conference talks, and merges them into one method labeled consensus / unique / disagree.

Every transcript is cleaned so no caption line repeats, and each run files a research report in a **Claude Research** folder on your claude.ai sidebar.

**Per video:**

1. **Read A** — the [`watch`](https://github.com/bradautomates/claude-video) skill extracts frames + transcript and Claude reads them.
2. **Read B** — the same link goes to Gemini, which watches the video natively.
3. **Reconcile** — both reads merge into one `spec.md`; every line is labeled `CONFIRMED`, `SINGLE`, or `CONFLICT`.
4. **You check only the conflicts.**
5. **skill-creator** writes the agent from the spec.

## Install (Claude Code on your computer)

Prerequisites: `ffmpeg` and `yt-dlp` (macOS: `brew install ffmpeg yt-dlp`), and a free Gemini key from https://aistudio.google.com/apikey.

Inside Claude Code:

```text
/plugin marketplace add bradautomates/claude-video
/plugin install watch@claude-video
/plugin marketplace add nicktrades6-coder/youtube-to-agent
/plugin install youtube-to-agent@youtube-to-agent
```

Start a new session. The first time `watch` runs it asks for your Gemini key.

## Use

Open Claude Code in an empty folder and say:

```text
Turn this tutorial into an agent: <YouTube link>
```

or

```text
/youtube-to-agent Build me an agent for cold email outreach. Do extensive research.
```

Tips: tutorials under ~15 minutes (or name a time range) and videos that show code on screen give the best results.

## Validate a spec by hand

```bash
python3 skills/youtube-to-agent/scripts/check_spec.py path/to/spec.md [--allow-open]
```
