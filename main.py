#!/usr/bin/env python3
"""One sentence: the backup plan for when the Wi-Fi dies completely."""
import os

TEXT = "When the Wi-Fi dies, I restart the router, then myself, then hold a family meeting around the one bar of signal like it's a campfire."

assert len(TEXT) + 1 <= 280
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
