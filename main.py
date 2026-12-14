"""Emit the too-honest deadline excuse.

Momentum was real; it was just momentum in a circle, polishing
the easy fifth while the hard remainder waited its turn.
One fixed line, written identically on every single run.
"""

from os import environ, makedirs
from os.path import join

EXCUSE = (
    "Honestly? I did the easy 20% three times, called it momentum, "
    "and saved the hard 80% for a future me who never showed up."
)


def confess() -> None:
    target_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(target_dir, exist_ok=True)
    with open(join(target_dir, "entry.txt"), "w", encoding="utf-8") as sink:
        sink.write(EXCUSE)


if __name__ == "__main__":
    confess()
