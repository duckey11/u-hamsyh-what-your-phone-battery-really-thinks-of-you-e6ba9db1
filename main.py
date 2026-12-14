import os

LINE = "I watched Rizky text 'on my way' 63 times from his pillow; tonight at 9 percent, I finally died before he did."


def main():
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
