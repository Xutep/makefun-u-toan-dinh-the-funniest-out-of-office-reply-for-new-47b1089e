import os

LINE = (
    "I'm out of office for New Year's Day, bravely starting my resolution "
    "to answer emails promptly tomorrow, once last night's champagne has "
    "finished answering for me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
