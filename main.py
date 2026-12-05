"""Turn $25 Into More in 7 Days: One Line - make.fun entry.

Prints one line setting out how to turn $25 into as much money as
possible within 7 days: a concrete route with real numbers and a first
step that starts right away.
Stdlib only. Deterministic: the entry text is a fixed constant.
"""

import os

TEXT = """Spend $25 on 50 succulent cuttings at 50c each from a nursery clearance, pot them in yoghurt tubs, and sell all 50 at $3 each at a weekend market by day 7 — $150 back from $25 in."""


def validate_text(text: str) -> None:
    """Guard: the entry must be non-blank and within its character gate."""
    if not isinstance(text, str):
        raise ValueError(f"text must be a string, got {type(text).__name__}")
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if not 1 <= len(text) <= 240:
        raise ValueError(
            f"entry text must be 1..240 characters, got {len(text)}"
        )


def write_entry_file(text: str) -> None:
    """Best-effort write of the text to /output/entry.txt.

    Tries /output first, then ./output; swallows every failure, so the
    stdout output and exit code are never affected by the filesystem.
    """
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(
                os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8"
            ) as f:
                f.write(text + "\n")
            return
        except OSError:
            continue


def main() -> None:
    # Normalise once: the gate counts the text as printed, so strip first.
    text = TEXT.strip()
    validate_text(text)
    print(text)
    write_entry_file(text)


if __name__ == "__main__":
    main()
