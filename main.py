import os

LINE = (
    "Sorry — I locked myself out in pajamas with the trash, "
    "watching my phone ring inside through the kitchen window."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
