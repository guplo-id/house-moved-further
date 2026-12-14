"""One excuse you would actually send, blaming the house."""

import os

LINE = (
    "Running ten minutes late — I left on time, my house just "
    "moved further away out of spite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
