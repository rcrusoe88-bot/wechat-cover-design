#!/usr/bin/env python3
"""Minimal self-check for make_cover.py.

Run: python scripts/test_make_cover.py
Exits non-zero when the gate stops rejecting an unusable background or stops
accepting a usable one.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def quiet_field() -> Image.Image:
    # Theme 6 draws #111111 text, so the field must be light to clear the 4.5:1 gate.
    return Image.new("RGB", (1584, 672), "#F6F4EA")


def intruding_field() -> Image.Image:
    """A filled block inside the title zone: too textured, too many edges, too large."""
    image = quiet_field()
    draw = ImageDraw.Draw(image)
    draw.rectangle((120, 120, 560, 420), fill="#111111")
    return image


def run(*extra: str) -> subprocess.CompletedProcess[str]:
    command = [sys.executable, str(HERE / "make_cover.py"), *extra]
    return subprocess.run(command, capture_output=True, text=True, encoding="utf-8", cwd=ROOT)


def main() -> int:
    failures: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        good = work / "quiet.png"
        bad = work / "busy.png"
        quiet_field().save(good)
        intruding_field().save(bad)

        common = ["--theme", "6", "--title", "in vivo CAR-T"]

        rejected = run("--input", str(bad), "--output", str(work / "bad.jpg"), *common)
        if rejected.returncode == 0:
            failures.append("a background with a structured mark in the title field was accepted")
        if (work / "bad.jpg").exists():
            failures.append("a rejected background still produced a cover file")

        audit = json.loads((work / "bad.jpg.audit.json").read_text(encoding="utf-8"))
        if audit.get("status") != "FAIL" or not audit.get("issues"):
            failures.append("the audit JSON does not record the blocking issues")

        accepted = run("--input", str(good), "--output", str(work / "good.jpg"), *common)
        if accepted.returncode != 0:
            failures.append(f"a quiet background was rejected: {accepted.stdout.strip()} {accepted.stderr.strip()}")
        elif not (work / "good.jpg").is_file():
            failures.append("an accepted background produced no cover file")
        else:
            with Image.open(work / "good.jpg") as cover:
                if cover.size != (1584, 672):
                    failures.append(f"cover canvas is {cover.size}, expected 1584x672")

        wide = work / "wide.png"
        quiet_field().resize((1600, 900)).save(wide)
        cropped = run(
            "--input", str(wide), "--output", str(work / "wide.jpg"),
            "--theme", "6", "--title", "in vivo CAR-T", "--crop-16-9",
        )
        if cropped.returncode != 0:
            failures.append(f"a 16:9 background was rejected after cropping: {cropped.stdout.strip()}")
        else:
            with Image.open(work / "wide.jpg") as cover:
                if cover.size != (1584, 672):
                    failures.append(f"cropped cover canvas is {cover.size}, expected 1584x672")

    for failure in failures:
        print("FAIL: " + failure)
    if not failures:
        print("PASS: make_cover.py rejects unusable backgrounds and composes usable ones")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
