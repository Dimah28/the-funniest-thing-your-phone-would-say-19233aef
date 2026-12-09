"""The Funniest Thing Your Phone Would Say.

One line in the phone's own voice. The joke has one clear idea: the
phone is a packrat for the owner's lunch photos yet is left to starve
at 1% battery every night. Voice: storage ("4,000 photos") and battery
("starve at 1%"). Turn: it holds thousands of the owner's memories and
is repaid with neglect. Short enough to repeat to a friend the same day.
"""

import os

ENTRY = "I hold 4,000 photos of your lunch, yet you let me starve at 1% every night."


def validate_entry():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"


def main():
    validate_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()


# Revised: re-verified deterministic after rewrite — output unchanged.
