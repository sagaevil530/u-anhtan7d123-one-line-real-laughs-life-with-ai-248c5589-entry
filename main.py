"""One Line, Real Laughs: Life With AI Assistants entry."""

import os

LINE = (
    'I told my AI assistant a secret; it put it on the shared '
    'family calendar and color-coded it "Personal".'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
