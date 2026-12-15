#!/usr/bin/env python3
"""Emit the "Azra Vehl" reusable image formula.

The artifact is entry.txt beside this file: a face/style/light lock, a slotted
prompt template, the same character in three scenes and a render checklist.
Those exact bytes go to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt), so every run writes identical output.
"""

import os
import pathlib

GATE_MAX_CHARS = 1000
HERE = pathlib.Path(__file__).resolve().parent


def formula() -> str:
    """Return the formula, checked against the gate it has to pass."""
    text = (HERE / "entry.txt").read_text(encoding="utf-8")
    if not text.strip() or len(text) > GATE_MAX_CHARS:
        raise ValueError(f"entry.txt is {len(text)} characters; gate allows 1-{GATE_MAX_CHARS}")
    return text


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(formula(), encoding="utf-8")


if __name__ == "__main__":
    main()
