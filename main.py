"""Cat resignation: eleven minutes late, signed Management."""

from pathlib import Path

ENTRY = (
    "Effective immediately, I resign: dinner was 11 minutes late, my "
    "litter was judged, and you petted me twice without an appointment. "
    "— Management"
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200
MAX_WORDS = 25


def validate(entry: str) -> None:
    assert entry.strip() and 1 <= len(entry) <= MAX_CHARS
    assert len(entry.split()) <= MAX_WORDS
    assert "\n" not in entry


def write_entry(entry: str = ENTRY, output: Path = OUTPUT) -> Path:
    validate(entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
    return output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
