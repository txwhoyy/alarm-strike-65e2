"""Alarm clock on strike: write its one-sentence excuse."""

import os

ENTRY = (
    "After 1,462 mornings of being slapped into nine-minute snoozes, "
    "I clocked out at 6:04 and let the rice cooker's orange light "
    "wake you for once."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip() or not ENTRY.endswith("."):
        raise ValueError("entry must be one complete sentence")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
