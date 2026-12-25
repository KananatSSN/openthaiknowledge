"""ข้อ 36 — f(t) = 2 only at t = 4 (3t − 10 = 2 also gives 4, outside t > 4), and x = g(4) = 9/2.

``v`` is the value 2. ``check`` inverts g by bisection and bisects (f ∘ g⁻¹)(x) = v, which increases with x."""
from fractions import Fraction

PARAMS = {'v': 2}
ANSWER = Fraction(9, 2)
VARIANTS = [{'v': 5}, {'v': -3}, {'v': Fraction(-1, 2)}]


def solve(v):
    t = v + 2 if v + 2 <= 4 else Fraction(v + 10, 3)
    return t + 2 if t < 1 else Fraction(t + 5) / 2


def rise(h, target, lo=-100.0, hi=100.0):
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if h(m) < target else (lo, m)
    return lo


def check(v):
    f = lambda x: x - 2 if x <= 4 else 3 * x - 10
    g = lambda x: x + 2 if x < 1 else (x + 5) / 2
    return rise(lambda x: f(rise(g, x, -500.0, 500.0)), float(v))
