from pathlib import Path

ENTRY = (
    "I survived three airports, one flooded street, "
    "and your cousin sitting on me to close the zipper.\n"
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
