"""Summarise Bambu Studio text toolpaths without executing or modifying them."""
import argparse
import json
import math
import re
from collections import defaultdict
from pathlib import Path


def features(lines, near=None, radius=1.0):
    heights = defaultdict(set)
    z = feature = None
    relative = False
    for raw in lines:
        line = raw.strip()
        if line.startswith("; Z_HEIGHT:"):
            z = float(line.split(":", 1)[1])
            if not math.isfinite(z):
                raise ValueError("Invalid Z height")
            feature = None
        elif line.startswith("; FEATURE:"):
            feature = line.split(":", 1)[1].strip()
        elif line.startswith(("M82", "M83")):
            mode = line.partition(";")[0].strip()
            if mode in ("M82", "M83"):
                relative = mode == "M83"
        elif (z is not None and feature and feature != "Custom"
              and line.startswith(("G1 ", "G2 ", "G3 "))):
            move = line.partition(";")[0]
            if not re.search(r"\s[XY]", move):
                continue
            extrusion = re.search(r"\sE(\S+)", move)
            if not extrusion:
                continue
            if not relative:
                raise ValueError("Expected M83 relative extrusion in Bambu Studio G-code")
            if float(extrusion[1]) > 0:
                heights[feature].add(z)
    if not heights:
        raise ValueError("No labelled extrusion moves found. Supply a Bambu Studio text .gcode file")
    report = {}
    for name, levels in sorted(heights.items()):
        row = dict(first_mm=min(levels), last_mm=max(levels), height_count=len(levels))
        if near is not None:
            row["in_window_mm"] = sorted(h for h in levels if abs(h - near) <= radius + 1e-8)
        report[name] = row
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+")
    parser.add_argument("--near-mm", type=float, help="Suspected failure height")
    parser.add_argument("--radius-mm", type=float, default=1, help="Half-width of height window")
    args = parser.parse_args()
    for value in (args.near_mm, args.radius_mm):
        if value is not None and (not math.isfinite(value) or value < 0):
            parser.error("Heights and radius must be finite and non-negative")
    reports = []
    for path in args.files:
        try:
            with path.open(encoding="utf-8") as stream:
                reports.append({"file": str(path), "features": features(
                    stream, args.near_mm, args.radius_mm)})
        except (OSError, ValueError) as exc:
            parser.error(f"{path}: {exc}")
    print(json.dumps(reports, indent=2))


if __name__ == "__main__":
    main()
