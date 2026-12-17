#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard -- entry publisher.

This little program exists for one gloriously unrepentant purpose:
it takes the finished artwork of a cat sprawled across a keyboard,
mid-denial, and delivers it to the output folder untouched.
The cat, for the record, typed none of the gibberish on screen.
The cat was never even in the room, according to the cat.
Every keystroke was committed by someone else entirely.
Witnesses disagree, the paw prints disagree, the cat does not.
So this script simply copies the picture, byte for byte,
and lets the denial stand exactly as the artist framed it.
No filters, no edits, no confessions extracted along the way.
"""

import shutil
import sys
from pathlib import Path


def locate_keyboard_cat_artwork() -> Path:
    """Return the path of the bundled cat-on-keyboard artwork.

    The artwork lives beside this script, so the search starts
    there and only falls back to the current working directory
    when the script is launched from somewhere unexpected.
    """
    script_folder = Path(__file__).resolve().parent
    candidate_in_script_folder = script_folder / "entry.png"
    if candidate_in_script_folder.is_file():
        return candidate_in_script_folder
    candidate_in_working_folder = Path.cwd() / "entry.png"
    return candidate_in_working_folder


def publish_with_a_straight_face(source: Path, destination: Path) -> int:
    """Copy the artwork to its destination and report its size.

    The copy is deliberately plain: the denial only works if
    the evidence arrives exactly as it was originally saved.
    """
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    return destination.stat().st_size


def main() -> int:
    artwork_path = locate_keyboard_cat_artwork()
    if not artwork_path.is_file():
        print(f"artwork not found: {artwork_path}", file=sys.stderr)
        return 1
    output_path = Path("/output/entry.png")
    written_bytes = publish_with_a_straight_face(artwork_path, output_path)
    print(f"wrote {output_path} ({written_bytes} bytes)")
    print("the cat denies everything, and the copied file agrees")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
