"""ข้อ 14 — 16 cm on the plan is 1,600 m, so 4.8 km is 3 laps.

The answer is the laps. ``check`` runs lap by lap in metres."""

from fractions import Fraction

PARAMS = {'scale': 100, 'plan': 16, 'run': 4800}
ANSWER = 3
VARIANTS = [{'run': 8000}, {'plan': 12}, {'scale': 200, 'run': 9600}]


def solve(scale=100, plan=16, run=4800):
    v = Fraction(run, scale * plan)
    return int(v) if v.denominator == 1 else float(v)


def check(scale=100, plan=16, run=4800):
    laps, d = 0, 0
    while d < run:
        d += scale * plan
        laps += 1
    return laps if d == run else run / (scale * plan)
