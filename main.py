#!/usr/bin/env python3
"""One line: the worst advice ever actually followed.

Writes the confession to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable locally.
"""

import os

LINE = (
    "Boss said 'fake it till you make it,' so I faked electrician "
    "for one afternoon and one live wire — my eyebrows left and never came back."
)

assert 1 <= len(LINE) <= 140, "entry must be 1 to 140 characters"
assert "\n" not in LINE, "entry must be one line"
assert LINE.strip(), "entry must not be only whitespace"


def main() -> None:
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE)
        except OSError:
            continue
        print(f"wrote {len(LINE)} chars to {target}")
        return
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
