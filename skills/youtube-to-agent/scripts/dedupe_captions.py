#!/usr/bin/env python3
"""Remove repeated caption lines from a transcript.

Handles the three ways captions repeat:
  1. exact repeats (same line again, anywhere in the transcript),
  2. rolling auto-captions (a line repeats the tail of the previous one, then adds words),
  3. contained lines (a line wholly contained in the previous one).

Input lines may carry a leading timestamp like "[12:34] text" or "[1:02:03] text"; it is kept.
Comparison ignores case, punctuation and extra spaces.

Usage:
  dedupe_captions.py IN [-o OUT]       write the cleaned transcript (stdout by default)
  dedupe_captions.py IN --check        exit 1 if any repeated caption line remains
  dedupe_captions.py REPORT.md --section "## Transcript"   only clean that section of a watch report
"""
import argparse
import re
import sys

STAMP = re.compile(r"^(\s*\[\d{1,2}:\d{2}(?::\d{2})?\]\s*)(.*)$")


def norm_words(text):
    return re.sub(r"[^\w\s']", " ", text.lower()).split()


def split(line):
    m = STAMP.match(line)
    return (m.group(1), m.group(2)) if m else ("", line)


def dedupe_lines(lines):
    out, seen, prev = [], set(), []
    for line in lines:
        stamp, text = split(line.rstrip("\n"))
        words = text.split()
        nw = norm_words(text)
        if not nw:
            out.append(line.rstrip("\n"))
            continue
        # rolling overlap: drop the longest prefix of this line that equals a suffix of the previous line
        k = min(len(nw), len(prev))
        while k > 0 and nw[:k] != prev[-k:]:
            k -= 1
        if k and len(norm_words(" ".join(words))) == len(nw):
            # map normalized word count back onto original words (same tokenization length in common case)
            words, nw = words[k:], nw[k:]
        elif k:
            nw = nw[k:]
            words = nw
        if not nw:
            continue  # fully contained in previous line
        key = " ".join(nw)
        if key in seen:
            continue  # exact repeat
        seen.add(key)
        prev = (prev + nw)[-50:]
        out.append(stamp + " ".join(words))
    return out


def repeats(lines):
    seen, dupes = set(), []
    for n, line in enumerate(lines, 1):
        key = " ".join(norm_words(split(line)[1]))
        if not key:
            continue
        if key in seen:
            dupes.append(f"line {n}: {line.strip()}")
        seen.add(key)
    return dupes


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path")
    ap.add_argument("-o", "--out")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--section", help='only process lines under this heading, e.g. "## Transcript"')
    a = ap.parse_args()
    with open(a.path, encoding="utf-8") as f:
        lines = f.read().splitlines()

    head, body, tail = [], lines, []
    if a.section:
        try:
            i = next(n for n, l in enumerate(lines) if l.strip() == a.section)
        except StopIteration:
            print(f"section {a.section!r} not found", file=sys.stderr)
            return 2
        j = next((n for n in range(i + 1, len(lines)) if lines[n].startswith("## ")), len(lines))
        head, body, tail = lines[: i + 1], lines[i + 1 : j], lines[j:]

    if a.check:
        dupes = repeats(body)
        for d in dupes:
            print(d)
        print(f"{len(dupes)} repeated caption line(s)")
        return 1 if dupes else 0

    cleaned = dedupe_lines(body)
    text = "\n".join(head + cleaned + tail) + "\n"
    print(f"[dedupe] {len(body)} -> {len(cleaned)} lines", file=sys.stderr)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
