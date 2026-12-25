"""ข้อ 10 — both terms are π/2 − x, so x = (π − 1)/2 ≈ 1.07, in (π/3, π/2).

1 is ``v``. The answer lists the intervals that hold x. ``check`` finds x by bisection."""
import math

PARAMS = {'v': 1}
ANSWER = (4,)
VARIANTS = [{'v': 2.5}, {'v': 1.8}, {'v': 1.3}]
ENDS = (0, math.pi / 6, math.pi / 4, math.pi / 3, math.pi / 2)


def solve(v):
    x = (math.pi - v) / 2
    return tuple(i for i in range(1, 5) if ENDS[i - 1] < x < ENDS[i])


def check(v):
    lo, hi = 0.0, math.pi / 2
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if math.asin(math.cos(x)) + math.acos(math.sin(x)) > v else (lo, x)
    return tuple(i for i in range(1, 5) if ENDS[i - 1] < lo < ENDS[i])
