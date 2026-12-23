"""The 2 AM Fridge Excuse.

A smart fridge, caught with every snack gone at 2 AM, offers its
one-sentence excuse. Running this writes that sentence to
/output/entry.txt.
"""

import os

ENTRY = "Past-you bribed me in ice cubes to lie: snacks staged a 2 AM jailbreak."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
