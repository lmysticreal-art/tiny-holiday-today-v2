"""Name a tiny holiday for today: Mayor Houseplant Day."""

import os

LINE = (
    "Mayor Houseplant Day: at 9:09 Mia elects the fern, "
    "Dad ties its napkin sash, Mom obeys its decree: water for everyone."
)
MAX_CHARS = 140


def validate(line):
    if "\n" in line or not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be one line of 1 to 140 characters")
    line.encode("utf-8")
    return line


def write_entry(path="/output/entry.txt"):
    validate(LINE)
    os.umask(0o022)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


def main():
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
