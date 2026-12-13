"""One-line review of being human. Writes /output/entry.txt."""
from pathlib import Path

LINE = (
    "Stunning graphics, but my character needs eight hours of charging, "
    "leaks from the eyes when sad, and the tutorial is just taxes. ★★☆☆☆"
)
MAX_WORDS = 25


def main() -> None:
    assert len(LINE.split()) <= MAX_WORDS, len(LINE.split())
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
