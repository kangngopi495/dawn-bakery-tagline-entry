"""Dawn Bakery Tagline Sprint entry.

Writes one short tagline for Dawn Bakery, the neighborhood bakery
whose ovens are warm before the sun is up, to /output/entry.txt.
"""

import os

TAGLINE = "Dawn Bakery: warm bread before the sun is up."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
