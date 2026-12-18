"""Wake the cat: deliver the finished artwork to the grader.

The image already exists beside this script as artwork.jpg. Running
the program copies those exact bytes to the output entry file, so
what gets judged is precisely the picture that was approved.
"""

import os
import shutil
from pathlib import Path


SOURCE = Path(__file__).resolve().parent / "artwork.jpg"


def output_file() -> Path:
    """Grader destination; folder overridable for local testing."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return folder / "entry.png"


def main() -> None:
    assert SOURCE.is_file()  # artwork must ship beside this script
    target = output_file()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Byte-for-byte copy: no recompression, no resizing, no metadata.
    shutil.copyfile(SOURCE, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
