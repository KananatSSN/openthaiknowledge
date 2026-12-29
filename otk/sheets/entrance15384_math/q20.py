"""ข้อ 20 — (2 − h)(1 + h)/(2 − h) → 3.

``check`` takes values on both sides of 2."""
PARAMS = {'a': 2}                               # (a − h)(1 + h) over a − h, h → a
ANSWER = 3
TOL = 1e-6
VARIANTS = [{'a': 1}, {'a': 5}]


def solve(a=2):
    return a + 1


def check(a=2):
    return sum((a + (a - 1) * h - h * h) / (a - h) for h in (a + 1e-6, a - 1e-6)) / 2
