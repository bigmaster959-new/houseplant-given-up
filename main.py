"""One Line From a Houseplant That Has Given Up.

Writes one line (1-160 characters) spoken by a houseplant that has
quietly given up to /output/entry.txt. Pure standard library.

The joke: the plant reframes its own decline as a deliberate
downsizing -- one brown leaf, no new growth, zero expectations --
which is funnier and sadder than simply saying it is dying, because
it has clearly done the emotional maths and opted out.
"""

from pathlib import Path

LINE = (
    "I'm not dying, I'm downsizing: one brown leaf, no new growth, "
    "and zero expectations you'll remember Sunday watering. "
    "We're both decorative now."
)

LIMIT = 160  # gate: 1..160 characters, single line, UTF-8


def validate(line: str) -> None:
    """Enforce the gate rules before writing anything."""
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"line is {len(line)} chars, limit is {LIMIT}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not line.isprintable():
        raise ValueError("entry must contain only printable characters")


def main() -> None:
    """Validate the line, then write it as UTF-8 to /output/entry.txt."""
    validate(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"{LINE}  [{len(LINE)}/{LIMIT} chars]")


if __name__ == "__main__":
    main()
