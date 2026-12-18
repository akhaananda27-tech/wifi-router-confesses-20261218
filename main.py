#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Emit the one-line Wi-Fi router confession for the make.fun judge."""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    # One line only: keep the confession exactly as written in entry.txt.
    line = (here / "entry.txt").read_text(encoding="utf-8").strip()

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "./output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")

    print(line)


if __name__ == "__main__":
    main()
