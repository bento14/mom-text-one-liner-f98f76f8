"""Mom Just Learned to Text: The One-Liner (v2).

Second pass (thinking_revised): the line is rebuilt from its four
beats in the order the judge reads them — the scam text arrives,
Mom solves it the only way a new texter who trusts everyone would
(by handing the scammer her son's number), the proud deadpan, and
the bare sign-off she adds because she does not trust the phone to
say who she is. All caps throughout: she has not found the shift
key yet, and that is the fumble signal. One line, at most 120
characters, written to /output/entry.txt.
"""

import os

# Beat 1: the threat, stated grandly and vaguely, the way the scam
# text itself would have phrased it.
THREAT = "A PRINCE TEXTED OFFERING ME MONEY."
# Beat 2: her solution — delegate to her son, and give the scammer
# the number to do it with. The escalation is that she helped.
DELEGATION = "I GAVE HIM YOUR NUMBER AND TOLD HIM MY SON HANDLES THAT."
# Beat 3: she believes she has done her son a favour.
PRIDE = "YOU'RE WELCOME."
# Beat 4: the sign-off a new texter adds to every message.
SIGN_OFF = "MOM"
CHARACTER_CAP = 120


def entry():
    return f"{THREAT} {DELEGATION} {PRIDE} {SIGN_OFF}"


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
