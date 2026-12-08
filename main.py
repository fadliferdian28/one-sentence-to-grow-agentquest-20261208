"""One-sentence entry for make.fun: One Sentence to Grow AgentQuest.

Writes a single growth idea to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only, deterministic: the same
sentence, byte for byte, on every run.
"""

import os
import sys

SENTENCE = (
    # The idea: one monthly grace day (a streak-saver) inside the existing
    # check-in flow. A single missed UTC day no longer wipes a long streak,
    # so holders who slip once keep coming back instead of giving up.
    "Give each holder one grace day a month that saves a streak after a "
    "single missed UTC day, because losing a 29-day streak to one busy day "
    "makes people quit checking in, while a saved streak keeps them coming "
    "back daily."
)


def main() -> int:
    text = SENTENCE
    size = len(text.encode("utf-8"))
    if not 1 <= size <= 240:
        print(f"entry must be 1-240 chars, got {size}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
