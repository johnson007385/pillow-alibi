"""The Pillow's Alibi: One Funny Line.

Writes one funny line (<=160 chars), spoken by a pillow defending itself
for making its owner late, to /output/entry.txt. Deterministic, stdlib only.
"""
import os

LINE = (
    "Yes, I held you down. That 9 a.m. meeting has killed better people, "
    "and you're my favorite hostage."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
