import os

ENTRY = "This is note 41. The other 40 are stuck behind it — one for every morning you walked straight past. Happy anniversary."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
