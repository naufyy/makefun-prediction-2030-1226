import os

ENTRY = (
    "In 2030 Grandma's pillbox will text the family group chat at 8 a.m.: "
    "'Taken. Stop asking. And whoever ate my pudding on Tuesday, the box saw you.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
