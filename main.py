"""Contest entry for "The Hundred-Play Pitch Jam".

A four-line pitch for an original game built to be replayed:
the dungeon rebuilds itself from the rooms you died in.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "Name: One More Floor\nHook: A roguelike where the dungeon rebuilds itself from the rooms you died in, so your worst mistakes become the map.\nCore loop: Pick a door, fight or sneak through a 30-second room, grab one relic, then decide whether to descend or cash out.\nWhy replay: Every run shuffles your past deaths into new traps, and relics combine into builds no two runs share."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
