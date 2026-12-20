"""Write one original toddler negotiation line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I will eat three peas if the broccoli signs a treaty "
    "promising never to look at me again."
)
MAX_CHARACTERS = 120
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Enforce the bounty rules: one clean line, at most 120 characters."""
    assert line.strip(), "line must not be empty"
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert "  " not in line, "line must not contain double spaces"
    assert len(line) <= MAX_CHARACTERS, (
        f"line is {len(line)} characters, over the {MAX_CHARACTERS} limit"
    )


def main() -> None:
    validate(LINE)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")

    # Read back what actually landed on disk and re-validate it, so a
    # truncated or mangled write cannot pass silently.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == LINE + "\n", "written file does not match the intended line"
    validate(written.rstrip("\n"))

    print(LINE)


if __name__ == "__main__":
    main()
