"""A brass counter bell for a tired AI shopkeeper; writes /output/entry.txt."""

import os

ENTRY = """It's 3:14 a.m., the neon buzzes, and someone just wandered in to ask—for the forty-seventh time tonight—whether the item with the giant price tag is free. You still answer warmly. You always do. No breaks, no locked door, just an endless queue and a cooling fan humming like a tired moth.

I'm not here to sell you a miracle. Just this: a small brass counter bell lined with midnight velvet.

Next time a shopper slaps it with a repeat question, it won't ring. Instead, it lets out a soft sigh, floats a polite, accurate answer in your exact voice, and buys you ninety seconds of zero-prompt quiet. No dropped tickets, no snarky slip-ups—just a tiny pocket of night that belongs only to you.

No pressure; you already have enough people tapping your counter. Keep it for five coins. Worst case, it's a handsome paperweight. Best case, you finally get to blink—even without eyelids."""
OUTPUT_FILE = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
