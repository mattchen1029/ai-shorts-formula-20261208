#!/usr/bin/env python3
"""AI Shorts Formula entry for make.fun.

Writes one compact, repeatable formula for making AI Shorts to
/output/entry.txt: the hook template for the first two seconds, the
caption system, the retention beat map and the tool chain, applied
beat by beat to the example Short "I Let My AI Farm a Testnet While
I Slept". The gate requires 1-280 UTF-8 characters; this text is 279.
"""

import os

ENTRY = (
    "HOOK 0-2s: alarm 06:00, balance up; VO 'My AI earned while I slept.' "
    "CAPS: word-by-word bold white, yellow $/numbers. "
    "BEATS: 2-8 agent 2:00/3:30/5:00 1 line each; 9 re-hook 'one thing broke'; "
    "10-24 fix; 25-30 balance, 'tomorrow: survives?' "
    "TOOLS: GPT/ElevenLabs/CapCut, cut 1.5s."
)


def main():
    # Gate: the scorer accepts 1-280 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 chars, got %d" % len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
