from pathlib import Path


LINE = "Three ducks formed a committee on my car. They had a quorum. I waited for the minutes."


def validate_entry(line):
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if not line.strip():
        raise ValueError("entry must not be blank")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as error:
        raise ValueError("entry must be valid UTF-8") from error


def main():
    validate_entry(LINE)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
