"""The houseplant has found a new confidant, and it is the cactus."""
import os

MESSAGE = (
    "Eight days without water, so I've started telling the cactus "
    "your secrets. He listens. He also never leaves."
)


def main():
    if len(MESSAGE) > 160:
        raise ValueError(len(MESSAGE))
    try:
        os.makedirs("/output", exist_ok=True)
        destination = "/output/entry.txt"
    except OSError:
        destination = "entry.txt"
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE + "\n")


main()
