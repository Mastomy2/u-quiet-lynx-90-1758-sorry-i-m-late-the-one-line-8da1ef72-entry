import os

LINE = (
    "Sorry, for two days I kept reopening this like a fridge, hoping a "
    "better reply had appeared inside. It hadn't — leftovers it is."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
