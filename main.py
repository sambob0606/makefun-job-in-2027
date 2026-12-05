"""Write one sharp line about what AI does to code review by 2027."""

import os

LINE = "By 2027, a code reviewer's whole job is catching the AI lying in its summary of its own diff"


def check_line(text):
    if not text.strip():
        raise ValueError("the line must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("the line must stay on one line")
    if len(text) > 140:
        raise ValueError("the line must fit in 140 characters")
    if ". " in text:
        raise ValueError("the line must be a single sentence")
    return text


def main():
    text = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
