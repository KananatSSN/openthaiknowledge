"""ข้อ 15 — 8·4ˣ ≥ 16ˣ means 4ˣ ≤ 8, x ≤ 3/2; only [−20, 0) keeps to that.

The answer lists the choices that work. ``check`` tests the inequality on a grid inside each interval."""
from math import log

SETS = ((-20, 0), (-15, 5), (-10, 10), (-5, 15))
PARAMS = {'k': 8, 'sets': SETS}
ANSWER = '1'
VARIANTS = [{'k': 1024}, {'k': 1, 'sets': ((-1, 1), (-9, 0), (-20, -2), (0, 3))}]


def solve(k=8, sets=SETS):
    top = log(k) / log(4)
    return ', '.join(str(i) for i, (a, b) in enumerate(sets, 1) if b <= top + 1e-9) or 'ไม่มี'


def check(k=8, sets=SETS):
    def holds(a, b):
        return all(k * 4 ** x >= 16 ** x * (1 - 1e-12) for x in (a + (b - a) * i / 1000 for i in range(1000)))
    return ', '.join(str(i) for i, (a, b) in enumerate(sets, 1) if holds(a, b)) or 'ไม่มี'
