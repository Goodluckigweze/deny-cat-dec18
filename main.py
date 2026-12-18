"""Deny Everything: The Cat on the Keyboard.

Writes the one-frame entry picture to /output/entry.png.
The picture ships in this repository as entry.png beside this file:
an orange tabby sprawled across a keyboard, one paw raised in denial,
the other still planted on the keys, gibberish glowing on the screen
above a green MESSAGE SENT stamp, swearing it has never seen this
keyboard.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        header = handle.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG picture")
    if os.path.getsize(source) > 1_048_576:
        raise ValueError("entry.png is over the 1 MiB gate")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
