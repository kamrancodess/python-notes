"""Create a simple summary of a text file."""

from pathlib import Path


SAMPLE_FILE = Path("sample_notes.txt")


def summarize_file(file_path: Path) -> dict[str, int]:
    """Return line, word, and character counts for a text file."""
    if not file_path.exists():
        file_path.write_text(
            "Python is powerful.\nIt is useful for AI and Machine Learning.\n",
            encoding="utf-8",
        )

    content = file_path.read_text(encoding="utf-8")
    lines = content.splitlines()
    words = content.split()

    return {
        "lines": len(lines),
        "words": len(words),
        "characters": len(content),
    }


def main() -> None:
    """Run the file summary tool."""
    summary = summarize_file(SAMPLE_FILE)

    print("File Summary Tool")
    print("-----------------")
    print(f"Lines      : {summary['lines']}")
    print(f"Words      : {summary['words']}")
    print(f"Characters : {summary['characters']}")


if __name__ == "__main__":
    main()
