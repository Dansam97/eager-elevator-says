"""What the Elevator Would Say — make.fun entry.

Writes the tournament-winning one-liner to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

ENTRY_TEXT = (
    "You know the doors close on their own, right? "
    "Every time you slap them, a little part of me dies."
)


MAX_CHARS = 120


def validate_entry(text: str) -> str:
    """Return the entry text exactly as it must be written.

    The gate requires UTF-8 text of 1 to 120 characters, not only
    whitespace. Strip any accidental trailing newline so the file
    holds exactly the entry text, then validate the cap and the
    encoding before anything is written.
    """
    cleaned = text.rstrip("\n")
    if not cleaned.strip():
        raise ValueError("entry text must not be empty or only whitespace")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry text is {len(cleaned)} characters, over the {MAX_CHARS} cap"
        )
    cleaned.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8-safe
    return cleaned


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(validate_entry(ENTRY_TEXT))


if __name__ == "__main__":
    main()
