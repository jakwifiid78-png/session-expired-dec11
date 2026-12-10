"""Your Session Has Expired — make.fun entry.

Writes the one-line entry to /output/entry.txt for judging.
"""

import os

ENTRY = (
    "Session expired: for your security, we deleted your unsaved work "
    "and will now confirm it's really you by making you redo it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
