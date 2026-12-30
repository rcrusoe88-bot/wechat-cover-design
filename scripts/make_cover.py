#!/usr/bin/env python3
"""Audit a text-free background and render the finished cover in one command.

This is the required entry point for the direct-image-generation path. It runs
the same gate as scripts/validate_cover.py, then the same compositor as
scripts/compose_cover.py, so a caller cannot skip the audit or the crop.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from PIL import Image

from compose_cover import BASE_CANVAS, build_parser, compose, normalize_canvas
from cover_quality import audit_report


def main() -> int:
    parser = build_parser()
    parser.prog = "make_cover.py"
    parser.add_argument(
        "--audit-output",
        type=Path,
        help="write the background audit JSON here (default: <output>.audit.json)",
    )
    parser.add_argument(
        "--audit-only",
        action="store_true",
        help="run the background gate and exit without drawing any text",
    )
    args = parser.parse_args()

    background = normalize_canvas(Image.open(args.input).convert("RGB"), args.crop_16_9)
    report = audit_report(background, args.theme)
    audit_path = args.audit_output or args.output.with_suffix(args.output.suffix + ".audit.json")
    audit_path.parent.mkdir(parents=True, exist_ok=True)
    audit_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    if report["status"] != "PASS":
        for issue in report["issues"]:
            print("FAIL: " + issue)
        print("Regenerate a text-free background; do not place title text over this image.")
        return 1

    if args.audit_only:
        print("PASS: background is clear for deterministic typography")
        return 0

    compose(args)
    print(f"PASS: cover written to {args.output} on a {BASE_CANVAS[0]}x{BASE_CANVAS[1]} canvas")
    print(f"audit: {audit_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
