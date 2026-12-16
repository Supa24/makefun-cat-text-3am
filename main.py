"""One-line text from a cat at 3 A.M."""

LINE = (
    "update: the hallway shadow moved again. i have hidden your left shoe "
    "as evidence. come home immediately. — management"
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
