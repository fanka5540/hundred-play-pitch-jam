"""Contest entry for "The Hundred-Play Pitch Jam" (v3).

A four-line pitch for an original game built to be replayed a hundred
times: a houseplant-sized volcano god whose worshippers keep building
their villages closer to the lava, and who remember every eruption.
Writes the entry to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

ENTRY_LINES = [
    "Name: Pocket Volcano",
    "Hook: You are a volcano god the size of a houseplant, and your worshippers keep building their villages closer to your lava for the views.",
    "Core loop: In the first 30 seconds you read three prayer cards — rain for the crops, warmth for the festival, no eruptions during the wedding — pick one eruption (puff, rumble or full lava) and aim it with a single drag.",
    "Why replay: Every island generates new villages, weather and rival gods, and your worshippers remember every eruption: they name their children, their festivals and their lawsuits after what you did.",
]
OUTPUT_PATH = "/output/entry.txt"


def entry_text():
    # The brief fixes the shape: exactly four labelled lines, in this order.
    assert len(ENTRY_LINES) == 4, "the pitch must have exactly four lines"
    assert ENTRY_LINES[0].startswith("Name:"), "line one names the game"
    text = "\n".join(ENTRY_LINES)
    assert len(text) <= 800, "pitch exceeds the 800-character cap"
    assert len(text.split()) <= 120, "pitch exceeds the 120-word cap"
    return text


def main():
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
