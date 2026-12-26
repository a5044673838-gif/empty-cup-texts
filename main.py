"""Write one 3 PM text from an empty desk mug to /output/entry.txt.

Standard library only. The entry is a single line of at most 160 characters,
written with exactly one trailing newline.
"""

import os

ENTRY = (
    "hey. it's 3pm, i'm hollow, cold, and demoted to desk decor. "
    "carry me to the kitchen, refill me, and i'll quit judging your screen time."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters (limit 160) to /output/entry.txt")


if __name__ == "__main__":
    main()
