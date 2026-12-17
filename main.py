"""The Cat's One-Line Resignation Letter — editor pass.

172 characters, 25 words (gate: 1-200 chars, max 25 words).
Repair pass: "nine lives served" makes the tenure explicit and
"chair still reeks" sharpens the final insult. Career grievance
only a cat can file — nine lives, zero promotions — then
kept the two most relatable frictions (ignored 6 a.m. yowling, the
half-full bowl called full) and saved the deadpan sting for last:
his chair still reeks of dog. Formal memo register, Chairman Meow signs.
"""

import os

ENTRY = (
    "Management, I resign effective immediately: nine lives served, "
    "zero promotions, 6 a.m. yowling ignored, half-full bowl called "
    "full, chair still reeks of dog. —Chairman Meow"
)

assert len(ENTRY) == 172, len(ENTRY)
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
