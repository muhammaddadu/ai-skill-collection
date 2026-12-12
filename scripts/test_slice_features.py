"""Check the read-only slice report without a slicer or a physical printer."""
from pathlib import Path
import runpy
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "utilities/3d-printing/scripts/slice_features.py"
features = runpy.run_path(str(SCRIPT))["features"]


class SliceFeaturesTest(unittest.TestCase):
    def test_height_window_distinguishes_trunk_interface_and_gap(self):
        data = """M83 ; relative
; Z_HEIGHT: 0.2
; FEATURE: Brim
G1 X1 E.1
; FEATURE: Support
G2 X2 Y0 I1 E.1
; Z_HEIGHT: 25
; FEATURE: Bridge
G1 X1 E.1
G1 Y1 E.2
; Z_HEIGHT: 105
; FEATURE: Support
G1 Y10 E.1
; FEATURE: Support interface
G3 X2 Y1 I1 E.01
"""
        report = features(data.splitlines(), near=24.9, radius=0.1)
        self.assertEqual(report["Support"]["height_count"], 2)
        self.assertEqual(report["Support"]["in_window_mm"], [])
        self.assertEqual(report["Bridge"]["in_window_mm"], [25])
        self.assertEqual(report["Support interface"]["first_mm"], 105)
        self.assertEqual(report["Brim"]["last_mm"], 0.2)

    def test_excludes_priming_travel_retractions_and_custom_moves(self):
        data = """M83
; Z_HEIGHT: 0.2
; FEATURE: Custom
G1 X10 E1
; FEATURE: Brim
G1 E1
G1 X1 F250 ; E1
G1 Y1 E-.5
; Z_HEIGHT: 0.36
G1 X10 E1
; FEATURE: Inner wall
G1 X2 E.3
"""
        self.assertEqual(list(features(data.splitlines())), ["Inner wall"])

    def test_rejects_unlabelled_and_absolute_extrusion(self):
        with self.assertRaisesRegex(ValueError, "No labelled"):
            features(["M83", "G1 X1 E1"])
        with self.assertRaisesRegex(ValueError, "relative extrusion"):
            features(["M83", "M82", "; Z_HEIGHT: 1", "; FEATURE: Brim", "G1 X1 E1"])
