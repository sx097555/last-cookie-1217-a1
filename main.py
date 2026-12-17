"""Last Cookie Excuse: a one-line comedy bout entry.

The excuse frames the theft as a favor for Santa, then lands the
punchline at the very end: the taste test consumed the evidence.
"""

import os

ENTRY = (
    "I was only taste-testing it for Santa, "
    "but quality control somehow required the whole cookie."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
