"""The Cat's One-Line Resignation Letter — editor pass.

166 characters, 25 words (gate: 1-200 chars, max 25 words).
Editor changes: traded the stock grievance list for a career
grievance only a cat can file — nine lives, zero promotions — then
kept the two most relatable frictions (ignored 6 a.m. yowling, the
half-full bowl called full) and saved the deadpan sting for last:
his chair smells of dog. Formal memo register, Chairman Meow signs.
"""

import os

ENTRY = (
    "Management, I resign effective immediately: nine lives, zero "
    "promotions, my 6 a.m. yowling ignored, half-full bowl called "
    "full, my chair smells of dog. —Chairman Meow"
)

assert len(ENTRY) == 166, len(ENTRY)
assert len(ENTRY.split()) == 25, len(ENTRY.split())
assert 1 <= len(ENTRY) <= 200
assert "\n" not in ENTRY  # one line


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
