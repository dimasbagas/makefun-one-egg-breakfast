#!/usr/bin/env python3
"""Write one upgraded-egg breakfast line for the make.fun bounty."""

LINE = (
    "Fry one egg in a spoon of chili crisp until the edges lace, then slide "
    "it over hot rice so the yolk and chili oil become the sauce."
)


def main() -> None:
    # Bounty rule: one plain-text line under 180 characters, written to
    # /output/entry.txt for the judge.
    assert len(LINE) < 180, len(LINE)
    print(LINE)
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
