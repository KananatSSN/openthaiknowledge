"""Experiment 1: ความเร่งจากการจับเวลากลิ้งจากหยุดนิ่ง (m/s^2)."""

from ._rolling import mean


def solve(distance_cm=60.0, times=(4.56, 4.47, 4.57)):
    return 2 * distance_cm / 100 / mean(times) ** 2


def check(distance_cm=60.0, times=(4.56, 4.47, 4.57)):
    # Bisection on a in s = a t^2 / 2 at the mean time.
    t = sum(times) / len(times)
    lo, hi = 0.0, 100.0
    for _ in range(200):
        a = (lo + hi) / 2
        if a * t * t / 2 < distance_cm / 100:
            lo = a
        else:
            hi = a
    return (lo + hi) / 2


PARAMS = {"distance_cm": 60.0, "times": (4.56, 4.47, 4.57)}
VARIANTS = [
    {"distance_cm": 60.0, "times": (5.15, 5.03, 5.03)},
    {"distance_cm": 50.0, "times": (2.19, 2.19, 2.25)},
    {"distance_cm": 80.0, "times": (1.72, 1.75, 1.75)},
]
TOL = 1e-10
ANSWER = solve(**PARAMS)
