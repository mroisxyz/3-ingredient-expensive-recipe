"""Writes one 3-ingredient recipe line (<=160 chars) to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Salmon, white miso, butter: mash miso into soft butter, sear salmon in a screaming-hot pan, "
    "baste, finish under the broiler."
)

MAX_CHARS = 160


def render() -> str:
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry is empty")
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit("entry is %d characters, over the %d gate" % (len(line), MAX_CHARS))
    return line


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
