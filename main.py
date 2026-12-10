"""Write the make.fun entry line to /output/entry.txt (session expired)."""

import os

ENTRY = (
    "Session expired: for your security, we deleted your unsaved work "
    "and will now confirm it's really you by making you redo it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


main()
