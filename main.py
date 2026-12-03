"""Write the laptop's one-line excuse to /output/entry.txt.

Reads the single line from line.txt (kept beside this file) and writes
its exact bytes to the output path, so the entry is deterministic:
same input bytes, same output bytes, every run.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT_PATH = OUT_DIR / "entry.txt"


def main() -> None:
    line = (HERE / "line.txt").read_bytes()
    text = line.decode("utf-8")  # fails loudly on non-UTF-8 input
    if not 1 <= len(text) <= 200 or text.strip() == "" or "\n" in text:
        raise ValueError("line.txt must hold one non-blank line of 1-200 characters")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_bytes(line)


if __name__ == "__main__":
    main()
