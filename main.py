import os

LINE = "At 3%, Raka, I powered 47 Miso videos ignoring you and one unsent 'I need help' draft, 19 days old. Wondering why nobody replies?"


def main():
    os.makedirs("/output", exist_ok=True)
    try:
        os.chmod("/output", 0o755)
    except OSError:
        pass
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
