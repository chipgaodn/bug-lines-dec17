"""Self-incriminating bug-report subject line: the brightness incident."""

from pathlib import Path

ENTRY = (
    "BUG: Screen went black when I dragged brightness to zero "
    "to save battery, and now I can't find the slider to undo it"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
