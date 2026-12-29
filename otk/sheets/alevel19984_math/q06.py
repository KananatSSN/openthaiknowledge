"""ข้อ 6 — log₃(5 − x) ≤ 2 with 5 − x > 0 means 0 < 5 − x ≤ 9, so the domain is [−4, 5).

The answer gives the two ends. ``check`` steps through x in sixteenths."""
import math

PARAMS = {'base': 3, 'c': 2, 's': 5}
ANSWER = (-4, 5)
VARIANTS = [{'base': 2, 'c': 3}, {'s': 1}, {'base': 5, 'c': 1}]


def solve(base=3, c=2, s=5):
    return (s - base ** c, s)


def check(base=3, c=2, s=5):
    def defined(x):
        return s - x > 0 and c - math.log(s - x) / math.log(base) >= -1e-12
    xs = [k / 16 for k in range(-800, 801) if defined(k / 16)]
    assert len(xs) == (xs[-1] - xs[0]) * 16 + 1
    return (xs[0], xs[-1] + 1 / 16)
