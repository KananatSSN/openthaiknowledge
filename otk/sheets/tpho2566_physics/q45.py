"""Experiment 2d: ค่าเฉลี่ยการควบคู่จากคาบถ่ายพลังงาน. Source readings or explicitly synthetic variants."""

from math import pi, sqrt


def solve(
    lengths=(0.491, 0.455, 0.383, 0.31, 0.239),
    periods=(3.588, 3.733333333333333, 3.7893333333333334, 4.102666666666667, 4.67),
    gravity=10.7,
):
    return sum(
        (2 * pi / t) ** 2 + 4 * pi / t * sqrt(gravity / length)
        for length, t in zip(lengths, periods)
    ) / len(lengths)


def check(
    lengths=(0.491, 0.455, 0.383, 0.31, 0.239),
    periods=(3.588, 3.733333333333333, 3.7893333333333334, 4.102666666666667, 4.67),
    gravity=10.7,
):
    values = []
    for length, period in zip(lengths, periods):
        difference = 2 * pi / period
        lo, hi = 0.0, 1000.0
        for _ in range(100):
            coupling = (lo + hi) / 2
            if sqrt(gravity / length + coupling) - sqrt(gravity / length) < difference:
                lo = coupling
            else:
                hi = coupling
        values.append((lo + hi) / 2)
    return sum(values) / len(values)


PARAMS = {
    "lengths": (0.491, 0.455, 0.383, 0.31, 0.239),
    "periods": (3.588, 3.733333333333333, 3.7893333333333334, 4.102666666666667, 4.67),
    "gravity": 10.7,
}
VARIANTS = [
    {
        "lengths": (0.491, 0.455, 0.383, 0.31, 0.239),
        "periods": (3.588, 3.733333333333333, 3.7893333333333334, 4.102666666666667, 4.67),
        "gravity": 8.56,
    },
    {
        "lengths": (0.491, 0.455, 0.383, 0.31, 0.239),
        "periods": (3.588, 3.733333333333333, 3.7893333333333334, 4.102666666666667, 4.67),
        "gravity": 11.77,
    },
    {
        "lengths": (0.491, 0.455, 0.383, 0.31, 0.239),
        "periods": (3.588, 3.733333333333333, 3.7893333333333334, 4.102666666666667, 4.67),
        "gravity": 13.91,
    },
]
TOL = 1e-08
ANSWER = 19.80096515063765
