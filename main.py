#!/usr/bin/env python3
"""Wi-Fi dies backup plan: one sentence, 1997, router indifference last."""
from pathlib import Path

PARTS = ("Wi-Fi's dead, so it's 1997: one person guards the router with a fork, ",
         "everyone else reads the cereal box aloud until it blinks, ",
         "and nobody mentions the router never cared.")


def build_line():
    line = "".join(PARTS).strip()
    assert "1997" in line and "fork" in line
    assert line.count(".") == 1
    assert "\n" not in line
    assert len(line) <= 240, len(line)
    return line


def emit():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    emit()
