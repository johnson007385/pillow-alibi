"""The Pillow's Alibi: One Funny Line.

Writes one funny line (<=160 chars), spoken by a pillow defending itself
for making its owner late, to /output/entry.txt. Deterministic, stdlib only.
"""
import os

LINE = (
    "Yes, I held you down. That 9 a.m. meeting has killed better people, "
    "and you're my favorite hostage."
)


def _write(directory: str) -> None:
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    # newline="\n" pins LF so the file is byte-identical on any platform.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


def main() -> None:
    # Explicit check, not assert: assert is stripped under `python -O`,
    # which would silently drop the 1-160 char guard.
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line must be 1-160 chars, got {len(LINE)}")
    try:
        _write("/output")
    except OSError:
        _write("output")


if __name__ == "__main__":
    main()
