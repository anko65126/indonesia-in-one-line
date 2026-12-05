"""Indonesia in One Line — entry program.

One line, at most 280 characters, promoting Indonesia to the world:
a first-person account of landing in Jakarta with almost no plan,
eating nasi goreng at 2 a.m., and changing the flight home twice
after sunrise over Mount Bromo. The program writes exactly that
line to /output/entry.txt. Pass a path as the first argument to
write somewhere else instead, which is handy for a local dry run.
"""

import sys
from pathlib import Path

ENTRY_LINE = (
    "I landed in Jakarta with 412,000 rupiah and no plan, ate nasi "
    "goreng from a street cart at 2 a.m. while a scooter carrying "
    "four people and a fridge rolled past, and by sunrise over Mount "
    "Bromo I had already changed my flight home twice."
)

OUTPUT_PATH = Path("/output/entry.txt")

# 236 characters, inside the 1-280 character gate.


def build_entry() -> str:
    """Return the entry line, enforcing the character gate."""
    line = ENTRY_LINE
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-280")
    if not line.strip() or "\n" in line:
        raise ValueError("entry must be a single non-blank line")
    return line


def main(argv: list[str]) -> None:
    line = build_entry()
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line + "\n":
        raise ValueError("round-trip check failed")
    if len(written.rstrip("\n")) != len(line):
        raise ValueError("written length differs from entry length")
    print(f"wrote {target} ({len(line)} chars)")


if __name__ == "__main__":
    main(sys.argv)
