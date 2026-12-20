#!/usr/bin/env python3
"""One sentence: the backup plan for when the Wi-Fi dies completely."""
import os

TEXT = "When the Wi-Fi dies, I restart the router, then myself, then hold a family meeting around the one bar of signal like it's a campfire."

assert len(TEXT) + 1 <= 280
assert "\n" not in TEXT

# Revision note, 20 December: the backup plan escalates from the
# router to the self to a family meeting around one bar of signal,
# treated like a campfire because, emotionally, it is one now.
WIFI_GATE = 280
assert len(TEXT) < WIFI_GATE

# Second revision, same morning: the campfire comparison carries
# the sentence, so everything before it stays brisk and practical.
# Restarting yourself is the middle step nobody admits to and
# everybody performs, standing in the hallway holding a phone up.
assert TEXT.count(".") == 1


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
