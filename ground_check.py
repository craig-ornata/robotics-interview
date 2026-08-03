#!/usr/bin/env python3
"""
ground_check.py

Classifies returns from the forward LiDAR as ground or obstacle, and decides
whether the machine should stop.

The sensor is mounted 2.4 m up on the front of the tractor and scans a single
vertical line ahead of the machine. Each frame is one scan: a set of beams at
known elevations, each reporting a range.

Usage:
    python3 ground_check.py frames/frame_01.csv
    python3 ground_check.py frames/*.csv
"""

import csv
import math
import sys

SENSOR_HEIGHT_M = 2.4
OBSTACLE_HEIGHT_M = 0.3
STOP_DISTANCE_M = 15.0
MIN_VALID_RETURNS = 4

_last_decision = None


def load_frame(path):
    """Read a frame CSV into a list of (elevation_deg, range_m, intensity)."""
    rows = []
    with open(path) as fh:
        for line in fh:
            if line.startswith("#") or line.startswith("elevation"):
                continue
            parts = line.strip().split(",")
            if len(parts) != 3:
                continue
            rows.append((float(parts[0]), float(parts[1]), int(parts[2])))
    return rows


def classify(rows):
    """Split returns into ground and obstacle points.

    Returns a list of (distance_m, height_m) for points judged to be obstacles.
    """
    obstacles = []
    for elevation_deg, range_m, intensity in rows:
        if range_m <= 0.0:
            continue

        e = math.radians(elevation_deg)
        distance_m = range_m * math.cos(e)
        z = range_m * math.sin(e)

        # height of the point above the ground
        height_m = SENSOR_HEIGHT_M + z

        if height_m > OBSTACLE_HEIGHT_M:
            obstacles.append((distance_m, height_m))

    return obstacles


def decide(rows):
    """Return (stop, nearest_obstacle_m) for one frame."""
    global _last_decision

    valid = [r for r in rows if r[1] > 0.0]
    if len(valid) < MIN_VALID_RETURNS:
        # not enough returns to judge this frame, so keep the previous decision
        return _last_decision

    obstacles = classify(rows)
    in_path = [d for d, h in obstacles if d < STOP_DISTANCE_M]

    if in_path:
        _last_decision = (True, min(in_path))
    else:
        _last_decision = (False, None)

    return _last_decision


def main():
    if len(sys.argv) < 2:
        print("usage: ground_check.py FRAME.csv [FRAME.csv ...]")
        return 1

    for path in sys.argv[1:]:
        rows = load_frame(path)
        stop, nearest = decide(rows)
        if stop:
            print("%s  STOP     nearest obstacle %.1f m" % (path, nearest))
        else:
            print("%s  no stop" % path)

    return 0


if __name__ == "__main__":
    sys.exit(main())
