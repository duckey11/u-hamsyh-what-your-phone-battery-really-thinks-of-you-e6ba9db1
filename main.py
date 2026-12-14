import os

ENTRY = "At 3%, I was Bima's flashlight through his 14-minute charger hunt. It was in his other hand. He's the drained one."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
