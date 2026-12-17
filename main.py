import os

LINE = "Grandma, I'm a data analyst: I read the supermarket's receipts to tell them you'll buy more soup when it rains."


def main():
    words = len(LINE.split())
    assert words <= 25, words
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(words, "words,", len(LINE), "characters")


if __name__ == "__main__":
    main()
