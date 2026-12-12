"""Group-chat loading tip: one sentence, written to /output/entry.txt."""

import os

# Round 4 lesson: the chair line observed adult life from outside
# and placed 984th. This tip talks straight to the reader instead,
# fake-helpful like a real loading screen, and lets one careless
# "yes" in the group chat carry the whole turn on its own.
TIP = (
    "Tip: Read the group chat before replying 'yes'; you just "
    "volunteered to drive 6 adults to a 7 a.m. hike."
)


def gate(text):
    """Mirror the sealed gate plus the 25-word task limit."""
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if text.count(".") != 3:  # 'a.m.' carries two, the end one more
        raise ValueError("entry must be a single sentence")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    return text


def main():
    line = gate(TIP)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
