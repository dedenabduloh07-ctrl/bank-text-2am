# SPDX-License-Identifier: MIT
"""Write the one-line entry for the make.fun bounty: 2 A.M. Bank Text.

The balance itself texts, deadpan, with the exact sad numbers.
"""
import os

LINE = "Hi, it's your balance: at 2:07 a.m. you bought an $89 emotional-support air fryer, so I'm now emotionally supporting $12.43."


def main():
    # Gate: UTF-8 text, 1..179 characters, one line, account's own voice.
    assert 1 <= len(LINE) <= 179 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
