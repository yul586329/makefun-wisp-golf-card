#!/usr/bin/env python3
"""Write the entry picture for the make.fun bounty: Draw Your Wisp Open Golf Card."""
import os, shutil
from pathlib import Path

def main():
    here = Path(__file__).resolve().parent
    data = (here / "entry.png").read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    w = int.from_bytes(data[16:20], "big"); h = int.from_bytes(data[20:24], "big")
    print("entry.png", w, "x", h, len(data), "bytes")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "entry.png", out / "entry.png")

if __name__ == "__main__":
    main()
