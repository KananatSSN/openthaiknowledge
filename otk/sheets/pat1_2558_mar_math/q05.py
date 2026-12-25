"""ข้อ 5 — a negative x makes the left side negative; for x > 0, ax + 1 > x gives x < 1/(1 − a). The solution set is
(0, 1/(1 − a)), which lies in (−1, 1/(1 − a)) for every a.

The stem keeps a general; the solver takes a = ½ and returns the two ends. ``check`` scans the printed inequality."""
from fractions import Fraction

PARAMS = {'a': Fraction(1, 2)}
ANSWER = (0, 2)
TOL = 1e-7
VARIANTS = [{'a': Fraction(1, 4)}, {'a': Fraction(2, 3)}, {'a': Fraction(4, 5)}]


def solve(a):
    return 0, 1 / (1 - a)


def check(a):
    a = float(a)
    holds = lambda x: x != 0 and (a * abs(x) + 1) / x > 1
    xs = [-20 + k / 50 + 0.0007 for k in range(2000)]
    ends = []
    for p, q in zip(xs, xs[1:]):
        if holds(p) != holds(q):
            left = holds(p)
            for _ in range(60):
                m = (p + q) / 2
                p, q = (m, q) if holds(m) == left else (p, m)
            ends.append(p)
    return tuple(ends)
