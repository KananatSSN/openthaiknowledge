"""ข้อ 12 — the left side is sin 12α sin 2α, so sin 12α = sin 6α, cos 6α = ½ and α = 10°.

``p`` is the 7; the others are p − 2 and p − 1, and α lies between 0° and 180°/(p − 1). ``check`` finds the root by bisection."""
import math
from fractions import Fraction

PARAMS = {'p': 7}
ANSWER = 10
VARIANTS = [{'p': 4}, {'p': 5}, {'p': 10}]


def solve(p):
    return Fraction(60, p - 1)


def check(p):
    s = lambda d: math.sin(math.radians(d))
    g = lambda a: s(p * a) ** 2 - s((p - 2) * a) ** 2 - s(2 * a) * s((p - 1) * a)
    end = 180 / (p - 1)
    xs = [end * (k + 0.37) / 500 for k in range(500)]
    spans = [(a, b) for a, b in zip(xs, xs[1:]) if g(a) * g(b) < 0]
    if len(spans) != 1:
        return None
    a, b = spans[0]
    for _ in range(100):
        m = (a + b) / 2
        a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
    return a
