"""Deny Everything: The Cat on the Keyboard.

Writes one 1024x1024 picture to the output directory: a tuxedo cat
sitting on a keyboard with both front paws raised in denial, while
its tail presses the spacebar and gibberish glows on the screen.
The PNG ships in this repository as cat.png and is copied verbatim,
so every run produces byte-identical output.
"""

import os
import shutil
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # the gate's 1 MiB limit


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "cat.png"
    data = source.read_bytes()
    # Fail loudly rather than ship a picture the gate would refuse.
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("cat.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"cat.png is {len(data)} bytes, over the 1 MiB gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = out_dir / "entry.png.tmp"
    shutil.copyfile(source, tmp)
    tmp.replace(out_dir / "entry.png")


if __name__ == "__main__":
    main()
