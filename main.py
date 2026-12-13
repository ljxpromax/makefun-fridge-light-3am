"""Your Fridge Light Saw Everything at 3 A.M. entry."""

import os


def build_line() -> str:
    parts = [
        "At 3 A.M. he whispered 'just water' to the cake, ",
        "then ate it standing up ",
        "like a raccoon in witness protection.",
    ]
    return "".join(parts)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    for required in ("cake", "just water"):
        if required not in line:
            raise ValueError(f"entry must mention {required!r}")


def main() -> None:
    line = build_line()
    validate(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
