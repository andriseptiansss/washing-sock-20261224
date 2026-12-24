#!/usr/bin/env python3
import os
from pathlib import Path

LINE = "i kept the grey ankle sock with the hole in it. you ran me on heavy soil at 11pm for three shirts, i'm not doing that for free"


def main():
    if not 1 <= len(LINE) <= 160 or "\n" in LINE:
        raise SystemExit("one line, 160 chars max")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
