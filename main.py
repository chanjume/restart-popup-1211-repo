"""Restart Required to Update: The Honest One-Line Popup.

Writes the brutally honest one-line popup text to /output/entry.txt.
Standard library only; no network, no input files. The output is a
single line with no trailing newline, so the gate counts exactly the
186 characters of the popup text.
"""

import os

ENTRY_TEXT = (
    "Restart Required to Install Updates: 40 unsaved tabs \u2014 the "
    "2-hour spreadsheet, the render at 98%, the password you swore "
    "you'd remember \u2014 die in 60 seconds. 'Later' buries them at 3 a.m."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
