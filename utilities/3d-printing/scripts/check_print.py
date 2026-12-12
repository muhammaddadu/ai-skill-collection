# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=1.26,<3", "trimesh>=4.5,<5"]
# ///
"""Read-only STL checks in mm and optional Bambu project metadata preview."""
import argparse
import json
import sys
from pathlib import Path
from zipfile import BadZipFile, ZipFile

import numpy as np
import trimesh


def project_settings(path):
    """Read only the global settings. Plate and object overrides need a slicer."""
    with ZipFile(path) as archive:
        item = archive.getinfo("Metadata/project_settings.config")
        if item.file_size > 8_000_000:
            raise ValueError("Oversized project settings")
        config = json.loads(archive.read(item))
    if not isinstance(config, dict) or not config.get("printer_model"):
        raise ValueError("Missing Bambu printer model")
    keys = ("printer_model", "nozzle_diameter", "filament_type", "curr_bed_type",
            "layer_height", "wall_loops", "sparse_infill_density",
            "sparse_infill_pattern", "enable_support", "support_type",
            "support_on_build_plate_only", "support_style", "support_threshold_angle",
            "tree_support_branch_diameter", "tree_support_wall_count",
            "support_top_z_distance", "support_interface_top_layers",
            "brim_type", "brim_width", "brim_object_gap", "initial_layer_speed",
            "initial_layer_infill_speed", "support_speed", "support_interface_speed")
    return {key: config.get(key) for key in keys}


def inspect_stl(path, expected, tolerance):
    # STL repeats vertices per triangle. Join exact copies without repairing gaps.
    with path.open("rb") as stream:
        mesh = trimesh.load_mesh(stream, file_type="stl", process=False)
    if mesh.is_empty or not np.isfinite(mesh.vertices).all():
        raise ValueError("Empty STL or non-finite vertices")
    vertices, inverse = np.unique(mesh.vertices, axis=0, return_inverse=True)
    faces = inverse.reshape(-1)[mesh.faces]
    solid = trimesh.Trimesh(vertices=vertices, faces=faces, process=False)
    checks = {
        "watertight": bool(solid.is_watertight),
        "consistent_winding": bool(solid.is_winding_consistent),
        "closed_positive_volume": bool(solid.is_watertight and solid.volume > 0),
        "no_degenerate_faces": bool(solid.nondegenerate_faces().all()),
        "no_duplicate_faces": bool(solid.unique_faces().all()),
    }
    if expected is not None:
        checks["within_xyz_tolerance"] = bool(
            np.all(np.abs(solid.extents - expected) <= tolerance)
        )
    return {"triangles": len(faces), "xyz_mm": solid.extents.tolist(), "checks": checks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stl", type=Path)
    parser.add_argument("--expect-mm", type=float, nargs=3, metavar=("X", "Y", "Z"))
    parser.add_argument("--tolerance-mm", type=float, default=0.1,
                        help="Absolute tolerance per axis, default 0.1 mm")
    parser.add_argument("--bambu", type=Path, help="Read global settings only from a Bambu 3MF")
    args = parser.parse_args()
    if not np.isfinite(args.tolerance_mm) or args.tolerance_mm < 0:
        parser.error("Tolerance must be finite and non-negative")
    if args.expect_mm and not all(np.isfinite(v) and v > 0 for v in args.expect_mm):
        parser.error("Expected dimensions must be finite and positive")
    try:
        report = inspect_stl(args.stl, args.expect_mm, args.tolerance_mm)
        if args.bambu:
            report["global_settings_only"] = project_settings(args.bambu)
    except (OSError, ValueError, KeyError, BadZipFile, RuntimeError, IndexError) as exc:
        print(f"Cannot inspect input: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return 0 if all(report["checks"].values()) else 1


if __name__ == "__main__":
    sys.exit(main())
