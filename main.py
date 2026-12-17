"""Eleven Minutes Late — text entry for make.fun bounty.

Bounty: u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28
Task shape: a cat's one-line resignation, at most 25 words and
200 characters.  The comedy is in the corporate register applied to
pet grievances, escalating in threes: dinner eleven minutes late,
the litter judged, and — the final straw — two unappointed pettings,
signed off by "Management" as if the cat outranked the household.

Running this module writes ENTRY, byte for byte, to /output/entry.txt.
No network, no randomness, no third-party dependencies.
"""

from pathlib import Path

ENTRY = (
    "Effective immediately, I resign: dinner was 11 minutes late, "
    "my litter was judged, and you petted me twice without an "
    "appointment. — Management"
)
MAX_CHARS = 200
MAX_WORDS = 25
OUTPUT = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Fail loudly if the entry ever drifts outside the bounty gate."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry:
        raise ValueError("entry must stay on one line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars; limit is {MAX_CHARS}")
    words = entry.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words; limit is {MAX_WORDS}")


def write_entry(entry: str = ENTRY, output: Path = OUTPUT) -> Path:
    validate(entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
    # Read back and compare, so a truncated or re-encoded output file
    # can never pass silently as the submitted entry.
    if output.read_text(encoding="utf-8") != entry:
        raise OSError(f"read-back mismatch for {output}")
    return output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
