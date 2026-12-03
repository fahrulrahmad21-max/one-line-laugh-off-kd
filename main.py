"""Entry for "The One-Line Laugh-Off".

Writes one funny line to /output/entry.txt. The gate accepts 1 to 200
characters, so the line is length-checked before it is written. The joke
is built as a plain setup with a literal-to-figurative twist.
"""

SETUP = "I told my suitcase there would be no vacation this year"
TWIST = "now I'm dealing with emotional baggage"

TEXT = f"{SETUP}, and {TWIST}."

assert 1 <= len(TEXT) <= 200, f"entry must be 1-200 chars, got {len(TEXT)}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
