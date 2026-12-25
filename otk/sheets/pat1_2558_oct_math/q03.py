"""ข้อ 3 — A: 0 < |x − 1| < 2. B: (x + 4)/((x + 1)(x − 2)) ≤ 0, so x ≤ −4 or −1 < x < 2, without x = 1.
A ∩ B = (−1, 2) − {1} ⊂ (−1, 3).

A is ||x − 1| − r| < r. The answer is the two ends of A ∩ B. ``check`` scans the printed inequalities."""
from fractions import Fraction

PARAMS = {'r': 1}
ANSWER = (-1, 2)
TOL = 1e-7
VARIANTS = [{'r': Fraction(1, 4)}, {'r': Fraction(3, 4)}, {'r': 2}]


def solve(r):
    return max(-1, 1 - 2 * r), min(2, 1 + 2 * r)


def check(r):
    def holds(x):
        return abs(abs(x - 1) - r) < r and 1 / (x + 1) >= (2 * x - 2) / (x * x - 3 * x + 2)
    r = float(r)
    xs = [-8 + k / 50 + 0.0007 for k in range(800)]
    ends = []
    for a, b in zip(xs, xs[1:]):
        if holds(a) != holds(b):
            left = holds(a)
            for _ in range(40):
                m = (a + b) / 2
                a, b = (m, b) if holds(m) == left else (a, m)
            ends.append(a)
    return tuple(ends)
