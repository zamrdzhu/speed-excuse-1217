#!/usr/bin/env python3
"""Write the umbrella's one-line excuse to /output/entry.txt.

Deterministic, standard library only, no network access. The output
directory can be overridden with MAKEFUN_OUTPUT_DIR for local testing;
the grader's default is /output.
"""

import os

# The umbrella speaks for itself, apologetic but unrepentant: it didn't
# vanish, it retired into witness protection after seeing what one gust
# of wind did to its cousin last spring.
LINE = (
    "Sorry, I didn't vanish — I saw one gust flip my cousin inside-out "
    "last spring, so I retired to the café stand and I'm now in "
    "witness protection."
)

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be exactly one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
