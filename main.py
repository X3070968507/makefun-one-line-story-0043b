import os

# One-line whole story entry.
LINE = "Every morning Mara watered the plastic fern her late husband had bought to fool her; the spring she finally threw it out, a real shoot was growing through its pot."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
