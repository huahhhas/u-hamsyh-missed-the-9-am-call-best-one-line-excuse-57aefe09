import os

LINE = (
    "Sorry — I was punctual at 8:59, just in last Tuesday's invite, "
    "presenting to a very attentive empty room."
)


def main():
    # Exactly one line, no trailing newline: the gate allows 1-120
    # characters, and a smaller text wins an exact tie.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
