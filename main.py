import os

ENTRY = "Next week, lucky number: the gas you'll overpay at 3am, selling five minutes before it runs without you."


def main() -> None:
    text = ENTRY.strip()
    words = text.split()
    assert 1 <= len(words) <= 20, len(words)
    assert 1 <= len(text) <= 140, len(text)
    assert text.strip(), "entry is only whitespace"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out = os.path.join(os.getcwd(), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    print(out)
    print(text)
    print(f"words: {len(words)}")
    print(f"chars: {len(text)}")


if __name__ == "__main__":
    main()
