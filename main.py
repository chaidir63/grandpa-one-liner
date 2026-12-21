import os

TEXT = (
    "Happy birthday to my favorite grandson. Don't tell the others. "
    "This is the group chat, isn't it. Fine: favorite is whoever brings pie."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT.strip())


if __name__ == "__main__":
    main()
