"""Contest entry for "The Hundred-Play Pitch Jam".

A four-line pitch for an original game built to be replayed:
you cook for the monsters under the city, and dinner decides who eats whom.
Writes the entry line to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "Name: Feed the Dark\nHook: You run the only restaurant that serves the monsters living under the city, and tonight's customers are species you have never cooked for.\nCore loop: In the first 30 seconds you take a monster's order, guess three ingredients from its teeth, claws and smell, cook one dish, and watch its face decide if you get paid or eaten.\nWhy replay: Every night seats a new mix of two hundred species with secret allergies and old rivalries, and your recipe book of dishes that killed nobody carries over between runs."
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
