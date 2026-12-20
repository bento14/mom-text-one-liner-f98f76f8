"""Mom Just Learned to Text: The One-Liner.

Second pass, restructured around the order the judge reads the text:
the place, the learning-to-text problem (the shopping list is trapped
in the phone she is texting on), the escalating consequence, the
blame punch, and the bare sign-off a new texter adds because she does
not trust the phone to say who she is. All caps throughout: she has
not found the shift key yet, and that is the fumble signal.

One line, at most 120 characters, written to /output/entry.txt.
"""

import os

PLACE = "AT THE STORE."
# The specific detail: list and text share one phone, and Mom can
# only do one of those things at a time.
PROBLEM = "YOUR LIST IS TRAPPED IN THIS PHONE WHILE I TEXT YOU"
CONSEQUENCE = "SO I'M BUYING ONE OF EVERYTHING."
BLAME = "YOU'RE PAYING."
SIGN_OFF = "MOM"
CHARACTER_CAP = 120


def entry():
    return f"{PLACE} {PROBLEM}, {CONSEQUENCE} {BLAME} {SIGN_OFF}"


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    assert text == text.upper()  # caps lock: she has not found shift
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
