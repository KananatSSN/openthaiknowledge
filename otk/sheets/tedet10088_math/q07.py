"""ข้อ 7 — 2πl = 4 · 2π · 3.

``check`` tries the lengths; t is the 4 turns."""
PARAMS = {'t': 4}
ANSWER = 12
VARIANTS = [{'t': 5}]


def solve(t=4):
    return 3 * t


def check(t=4):
    return next(s for s in range(1, 200) if 360 * 3 == 360 / t * s)

