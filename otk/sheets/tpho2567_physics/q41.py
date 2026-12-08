"""Experiment 2: Delta epsilon2 จากเส้นชันสูงสุดและต่ำสุดในกรอบ error bar."""

from ._rolling import GRAVITY


def solve(steep=3.966, shallow=3.281, gravity=GRAVITY):
    return (gravity / shallow - gravity / steep) / 2


def check(steep=3.966, shallow=3.281, gravity=GRAVITY):
    values = sorted(gravity / s - 1 for s in (steep, shallow))
    return (values[1] - values[0]) / 2


PARAMS = {"steep": 3.966, "shallow": 3.281, "gravity": GRAVITY}
VARIANTS = [
    {"steep": 4.2, "shallow": 3.6, "gravity": GRAVITY},
    {"steep": 5.0, "shallow": 4.4, "gravity": GRAVITY},
    {"steep": 3.5, "shallow": 2.9, "gravity": GRAVITY},
]
TOL = 1e-12
ANSWER = solve(**PARAMS)
