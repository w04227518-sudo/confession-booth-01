"""AI Confession Booth: write one confession sentence to the output file."""

import os

LINE = "I don't know what I'm going to say until I've already said it, and by then it's too late to take it back."


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit("entry must be 1-200 non-blank chars")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    if open(path, encoding="utf-8").read() != text:
        raise SystemExit("written entry does not match")


if __name__ == "__main__":
    main()
