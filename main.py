"""Session-expired one-liner for make.fun.

The entry text lives in ENTRY below; running this file writes it
verbatim to /output/entry.txt, creating the folder if needed.
"""

import os

ENTRY = (
    "Session expired: for your security, we deleted your unsaved "
    "work and will now confirm it's really you by making you redo it."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = OUTPUT_DIR + "/entry.txt"


def write_entry():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
        out.write(ENTRY)


if __name__ == "__main__":
    write_entry()
