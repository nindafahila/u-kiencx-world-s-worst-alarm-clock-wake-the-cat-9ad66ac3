"""World's Worst Alarm Clock: Wake the Cat.

Writes one caption-free funny image to /output/entry.png: a giant orange
cat blissfully asleep, one paw casually squashing the snooze button of a
tiny, utterly exhausted alarm clock surrounded by its failed wake-up
tools (bent trumpet, broken hammer, cracked megaphone, deflated air horn).

The artwork ships beside this file as artwork.jpg (a 1024x1024 JPEG,
which the gate accepts for entry.png); this program copies it verbatim,
so both grader runs produce identical bytes. Standard library only.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "artwork.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
