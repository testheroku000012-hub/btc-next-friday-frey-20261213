"""BoJ Friday: $45,840

Entry for the make.fun bounty
u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c

One exact Bitcoin price for next Friday's close, one reason:
the Bank of Japan hikes that morning and yen-funded longs are
sold into thin pre-Christmas liquidity.

Pure standard library. Writes the entry text to
/output/entry.txt, falling back to ./output/entry.txt.
"""

import os
import re

ENTRY = (
    "Bitcoin closes Friday, Dec 18 at $45,840: the BoJ hikes to 1.50% "
    "that morning, and yen-funded longs get sold into thin "
    "pre-Christmas liquidity."
)


def validate(text):
    """Gate checks: 1-160 characters, exactly one dollar price."""
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside 1-160"
    prices = re.findall(r"\$[0-9][0-9,]*", text)
    assert len(prices) == 1, f"expected exactly one price, found {prices}"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")  # must be valid UTF-8


def write_entry(text):
    """Write text + newline to /output/entry.txt, else ./output/entry.txt."""
    payload = text + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
        return path


def main():
    validate(ENTRY)
    path = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
