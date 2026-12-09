"""Compare saved B307 transition tracks without launching Chromium again.

Usage: python breach/tests/compare_b307_tracks.py BASELINE_DIR CANDIDATE_DIR
Use equal-scenario browser_b307_transitions.py outputs with all six contexts and 54 air paths.
This is a numerical regression screen, never a visual approval.
"""
import argparse
import json
import math
from pathlib import Path
import unittest

PREFIXES = {f"{w}{s}" for w in (1280, 360, 656) for s in ("", "-mirror")}
AIR_PATHS = {f"vark-air-{action}-{form}" for action in ("shift", "x", "e") for form in range(3)}
SEGMENT_STEP_LIMIT = 3.074
SEGMENT_MIN = 3.5


def require(condition, message):
    if not condition:
        raise ValueError(message)


def number(x, label):
    require(type(x) in (int, float) and math.isfinite(x), f"{label}: non-finite/non-number")
    return x


def point(p, label):
    return tuple(number(p[k], f"{label}.{k}") for k in ("x", "y"))


def read_tracks(directory):
    files = {p.name.removesuffix("-tracks.json"): p for p in directory.glob("*-tracks.json")}
    require(files.keys() == PREFIXES, f"{directory}: expected six full viewport/direction tracks; found {sorted(files)}")
    return {k: json.loads(p.read_text(encoding="utf-8")) for k, p in files.items()}


def measure(samples, label):
    require(len(samples) >= 2, f"{label}: need at least two frames")
    frames = []
    for i, row in enumerate(samples):
        tag = f"{label} frame {i}"
        require(len(row["elbows"]) == 2, f"{tag}: missing arm")
        arms = []
        for e, hand in zip(row["elbows"], ("rear", "front")):
            lengths = tuple(number(e[k], tag) for k in ("upper", "lower"))
            require(min(lengths) > 0, f"{tag}: non-positive segment")
            arms.append((lengths, point(e["joint"], tag), point(row[hand], tag)))
        axis = point(row["weaponAxis"], tag)
        require(math.hypot(*axis) > 0, f"{tag}: zero weapon axis")
        frames.append((arms, axis, row.get("phase"), row.get("tip"), point(row["weaponTip"], tag)))
    minimum = min((v, i) for i, (arms, *_) in enumerate(frames) for arm in arms for v in arm[0])
    step = (0., None)
    excess = (0., None)
    axis_step = (0., None)
    same_tip = (0., None)

    def peak(current, value, frame):
        return (value, frame) if value > current[0] else current
    for i, (a, b) in enumerate(zip(frames, frames[1:]), 1):
        for old, new in zip(a[0], b[0]):
            step = peak(step, max(abs(x-y) for x, y in zip(old[0], new[0])), i)
            excess = peak(excess, math.dist(old[1], new[1])-math.dist(old[2], new[2]), i)
        u, v = a[1], b[1]
        angle = abs(math.degrees(math.atan2(u[0]*v[1]-u[1]*v[0], u[0]*v[0]+u[1]*v[1])))
        axis_step = peak(axis_step, angle, i)
        if a[3] == b[3]:
            same_tip = peak(same_tip, math.dist(a[4], b[4]), i)
    return dict(min_segment=minimum, max_segment_step=step, max_elbow_excess=excess,
                max_axis_step_deg=axis_step, max_same_form_tip_step=same_tip)


def air_failures(name, metrics):
    failures = []
    if metrics["min_segment"][0] <= SEGMENT_MIN:
        failures.append(f"minimum segment {metrics['min_segment']}")
    step = round(metrics["max_segment_step"][0], 3)
    if step > SEGMENT_STEP_LIMIT:
        failures.append(f"segment step {metrics['max_segment_step']}")
    if name == "vark-air-shift-1" and step >= 2.6:
        failures.append(f"shift-1 segment step {metrics['max_segment_step']}")
    return failures


def compare(baseline, candidate):
    require(baseline.keys() == candidate.keys() == PREFIXES, "incomplete viewport/direction coverage")
    report, failures = {}, []
    for prefix in sorted(PREFIXES):
        a, b = baseline[prefix], candidate[prefix]
        require(a.keys() == b.keys(), f"{prefix}: path mismatch")
        air = {k for k in a if k.startswith("vark-air-")}
        require(air == AIR_PATHS, f"{prefix}: expected nine Vark air paths; found {sorted(air)}")
        for name in sorted(a):
            tag = f"{prefix}/{name}"
            require(len(a[name]) == len(b[name]) and len(a[name]) > 0, f"{tag}: frame count mismatch")
            require([x.get("phase") for x in a[name]] == [x.get("phase") for x in b[name]],
                    f"{tag}: phase mismatch")
            if name not in air:
                continue
            old, new = measure(a[name], tag + " baseline"), measure(b[name], tag + " candidate")
            report[tag] = {"baseline": old, "candidate": new}
            failures.extend(f"{tag}: {failure}" for failure in air_failures(name, new))
    return {"air_paths": len(report), "screen_failures": failures, "paths": report,
            "visual_approval": False}


class SelfTest(unittest.TestCase):
    def fixture(self, delta=0):
        def p(x, y=0):
            return dict(x=x, y=y)
        def row(step):
            return dict(phase="tick", elbows=[dict(upper=8+step, lower=7, joint=p(4))]*2,
                        rear=p(10), front=p(10), weaponAxis=p(1), weaponTip=p(20), tip=20)
        return {prefix: {path: [row(0), row(delta)] for path in AIR_PATHS} for prefix in PREFIXES}

    def test_complete(self):
        r = compare(self.fixture(), self.fixture(1))
        self.assertEqual(r["air_paths"], 54)
        self.assertEqual(r["screen_failures"], [])
        self.assertFalse(r["visual_approval"])

    def test_limit(self):
        self.assertEqual(len(compare(self.fixture(), self.fixture(4))["screen_failures"]), 60)

    def test_missing_path(self):
        b = self.fixture()
        b["360"].pop(next(iter(AIR_PATHS)))
        with self.assertRaises(ValueError):
            compare(self.fixture(), b)

    def test_phase_mismatch(self):
        b = self.fixture()
        b["360"][next(iter(AIR_PATHS))][1]["phase"] = "other"
        with self.assertRaises(ValueError):
            compare(self.fixture(), b)

    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            compare(self.fixture(), self.fixture(float("nan")))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path, nargs="?")
    parser.add_argument("candidate", type=Path, nargs="?")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(SelfTest)
        return 0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1
    if args.baseline is None or args.candidate is None:
        parser.error("provide baseline and candidate directories")
    try:
        report = compare(read_tracks(args.baseline), read_tracks(args.candidate))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(2, f"Invalid comparison: {exc}\n")
    if args.out:
        args.out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    for failure in report["screen_failures"]:
        print(failure)
    print(f"{report['air_paths']} matched air paths; {len(report['screen_failures'])} numerical screen failures; visual approval unchanged")
    return 1 if report["screen_failures"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
