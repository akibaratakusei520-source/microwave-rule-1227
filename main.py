"""One Polite Rule for the Office Microwave."""

import os

LINE = (
    "Please cover your food: the microwave is a shared elevator, "
    "and nobody wants to ride with your fish curry's ghost all week."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
