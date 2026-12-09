#!/usr/bin/env python3
"""Describe Your Cat in One Line -- make.fun entry.

Writes one line describing the entrant's cat to /output/entry.txt.
Deterministic: the same line every run, no input, no network.
"""

import os

ENTRY = "My cat chewed my monstera down to one leaf, then moved into the empty pot and purred like she'd renovated the place."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
