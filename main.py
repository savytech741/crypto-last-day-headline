#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — make.fun bounty entry.

Prints one sharp, funny newspaper headline for crypto's last day,
and writes the exact same line to entry.txt for the judge.
"""

import os

HEADLINE = "Crypto, 17, Dies Suddenly; Survived by 40,000 Memecoins and One Man Still Yelling 'Buy the Dip'"


def main() -> None:
    print(HEADLINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
