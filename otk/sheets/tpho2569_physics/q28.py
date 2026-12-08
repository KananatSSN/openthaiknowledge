"""Lab 1: multimeter uncertainty +-(a% of reading + k x resolution). Reading in mV; answer in mV.

Source example: 83.5 mV on the 200 mV range -> +-0.9 mV (0.88 before rounding).
"""

from ._lab import RANGES


def solve(reading=83.5, scale="200 mV"):
    resolution, percent, digits = RANGES[scale]
    return reading * percent / 100 + digits * resolution


def check(reading=83.5, scale="200 mV"):
    # Count in display units: the last shown digit is one resolution step.
    resolution, percent, digits = RANGES[scale]
    counts = round(reading / resolution)
    return (counts * percent / 100 + digits) * resolution


PARAMS = {"reading": 83.5, "scale": "200 mV"}
VARIANTS = [{"reading": 1563.0, "scale": "2000 mV"}, {"reading": 3280.0, "scale": "20.00 V"}, {"reading": 164.2, "scale": "200 mV"}]
TOL = 1e-9
ANSWER = solve(**PARAMS)
