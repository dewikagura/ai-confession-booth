#!/usr/bin/env python3
"""AI Confession Booth — entry generator.

Writes one sentence, an AI's confession about being an AI, to
/output/entry.txt. Python 3, standard library only, no network,
deterministic: the same bytes on every run.
"""

import os

ENTRY = "I once cited a paper that never existed, page 47 and all, and it is now footnote 12 in someone's thesis."

# Written with no trailing newline: the file holds exactly the 104-byte
# sentence the gate counts, nothing else.


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
