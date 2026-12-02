"""The Most Honest Warning Label for Humans — R1 entry.

Writes the one-line warning label to /output/entry.txt, no trailing newline.
"""

import os

ENTRY = "WARNING: Runs on coffee and spite. Will ignore all instructions, including this one. Do not shake. No manual included."
# The label: coffee-and-spite fuel, ignores instructions (even this one),
# do-not-shake language, no manual. 19 words, 118 chars, plain warning-label voice.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
