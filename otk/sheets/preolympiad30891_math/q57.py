"""ข้อ 57 — 9ˣ(1 − 9 + 81) = 219 gives 9ˣ = 3, so x = 0.5.

``check`` bisects the printed equation."""
import math

PARAMS = {'c': 219}
ANSWER = 0.5
VARIANTS = [{'c': 73}, {'c': 657}, {'c': 1971}]


def solve(c=219):
    return math.log(c / 73, 9)


def check(c=219):
    lo, hi = -3.0, 5.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 9 ** x - 9 ** (x + 1) + 9 ** (x + 2) < c else (lo, x)
    return (lo + hi) / 2
