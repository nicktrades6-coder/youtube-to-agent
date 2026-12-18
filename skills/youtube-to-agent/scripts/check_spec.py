#!/usr/bin/env python3
"""Validate a youtube-to-agent spec.md or method.md: every line labeled, conflicts well-formed.

Usage: check_spec.py SPEC.md [--allow-open]
Exit 0 = valid. Exit 1 = problems (listed). Prints label counts and open items.
"""
import re
import sys

# Per-video labels, then cross-creator synthesis labels (niche mode).
LABELS = ["CONFIRMED", "SINGLE:local", "SINGLE:gemini", "CONFLICT", "GAP", "RESOLVED",
          "CONSENSUS", "UNIQUE", "DISAGREE"]
LABEL_RE = re.compile(
    r"^\[(CONFIRMED|SINGLE:local|SINGLE:gemini|CONFLICT|GAP|RESOLVED"
    r"|CONSENSUS (\d+)/(\d+)|UNIQUE:[^\]]+|DISAGREE)\]\s+\S")


def check(text, allow_open=False):
    counts = {l: 0 for l in LABELS}
    errors, open_items = [], []
    started = in_fence = False
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.startswith("## "):
            started = True
            continue
        if not started or not line.strip() or line.startswith("#"):
            continue
        if raw.startswith("  ") or raw.startswith("\t"):
            continue  # continuation of the previous item
        m = LABEL_RE.match(line)
        if not m:
            errors.append(f"line {n}: missing or unknown label: {line[:100]}")
            continue
        label = m.group(1)
        if label.startswith("CONSENSUS"):
            k, n_total = int(m.group(2)), int(m.group(3))
            if not 2 <= k <= n_total:
                errors.append(f"line {n}: CONSENSUS k/N needs 2 <= k <= N")
            label = "CONSENSUS"
        elif label.startswith("UNIQUE:"):
            label = "UNIQUE"
        counts[label] += 1
        if label == "CONFLICT":
            if "local:" not in line or "gemini:" not in line:
                errors.append(f"line {n}: CONFLICT must give both 'local:' and 'gemini:' versions")
            open_items.append(f"line {n}: {line}")
        elif label == "DISAGREE":
            if line.count("|") < 1:
                errors.append(f"line {n}: DISAGREE must list each creator's version separated by ' | '")
            open_items.append(f"line {n}: {line}")
        elif label == "GAP":
            open_items.append(f"line {n}: {line}")
    if not started:
        errors.append("no '## ' sections found")
    if open_items and not allow_open:
        errors.append(f"{len(open_items)} unresolved CONFLICT/DISAGREE/GAP item(s) remain")
    return counts, errors, open_items


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    with open(args[0], encoding="utf-8") as f:
        counts, errors, open_items = check(f.read(), "--allow-open" in argv)
    single = counts["SINGLE:local"] + counts["SINGLE:gemini"]
    print(f"confirmed={counts['CONFIRMED']} single={single} "
          f"(local={counts['SINGLE:local']}, gemini={counts['SINGLE:gemini']}) "
          f"conflict={counts['CONFLICT']} gap={counts['GAP']} resolved={counts['RESOLVED']}")
    if counts["CONSENSUS"] or counts["UNIQUE"] or counts["DISAGREE"]:
        print(f"consensus={counts['CONSENSUS']} unique={counts['UNIQUE']} disagree={counts['DISAGREE']}")
    if open_items:
        print("\nNeeds human review:")
        for item in open_items:
            print("  " + item)
    if errors:
        print("\nINVALID:")
        for e in errors:
            print("  " + e)
        return 1
    print("\nOK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
