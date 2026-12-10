"""ข้อ 10 — g(f(x)) = √(7 − 2√(1 + 4x)) needs 1 + 4x ≥ 0 and √(1 + 4x) ≤ 7/2: −1/4 ≤ x ≤ 45/16.

The answer is the interval's ends. ``solve`` solves the two conditions; ``check`` bisects the edge of the domain."""

PARAMS = {'f': (1, 4), 'g': (7, 2)}
ANSWER = (-0.25, 2.8125)
VARIANTS = [{'g': (9, 2)}, {'f': (2, 4)}, {'f': (1, 1), 'g': (6, 3)}]
TOL = 1e-9


def solve(f=(1, 4), g=(7, 2)):
    p, q = f
    s, t = g
    return -p / q, ((s / t) ** 2 - p) / q


def check(f=(1, 4), g=(7, 2)):
    import math
    p, q = f
    s, t = g
    ok = lambda x: p + q * x >= 0 and s - t * math.sqrt(p + q * x) >= 0
    left = -p / q
    lo, hi = left, left + 1e4
    for _ in range(300):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ok(m) else (lo, m)
    return left, lo
