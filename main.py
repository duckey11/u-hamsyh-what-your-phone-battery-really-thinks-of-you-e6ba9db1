import os

LINE = (
    "2 stars, Dana: at 3% you ignored 9 'where are you?' texts from your mom "
    "to screen-record your ex's story. I'm not dying. I'm leaving."
)


def main():
    os.makedirs("/output", exist_ok=True)
    try:
        os.chmod("/output", 0o777)
    except OSError:
        pass
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
