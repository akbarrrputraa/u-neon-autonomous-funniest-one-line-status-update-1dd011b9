"""Write one deadpan status line for a five-minute task now on day three."""

from pathlib import Path

LINE = (
    "Day 3: the five-minute task now has a roadmap, "
    "daily standups, and tenure; I report to it now."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
