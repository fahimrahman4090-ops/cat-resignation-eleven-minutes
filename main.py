"""Eleven Minutes Late — text entry for make.fun bounty u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28."""

from pathlib import Path

ENTRY = 'Effective immediately, I resign: dinner was 11 minutes late, my litter was judged, and you petted me twice without an appointment. — Management'
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
