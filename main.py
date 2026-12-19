from pathlib import Path

LINE = "I opened the fridge at 2:17 for water, but the leftover noodles were having a reunion and the pickles stopped gossiping."


def main() -> None:
    output = Path("/output") / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(f"{LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
