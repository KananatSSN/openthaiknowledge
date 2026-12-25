"""ข้อ 4 — for −2 ≤ x ≤ 1 the left side is (2 − 2x) + (x + 2) = 4 − x, so every such x works; outside there is nothing new.
A = [−2, 1] ⊂ (−3, 2).

The equation is |2p − 2x| + |x + q| = 2p + q − x. The answer is the two ends of A. ``check`` tests a grid of eighths."""
from fractions import Fraction

PARAMS = {'p': 1, 'q': 2}
ANSWER = (-2, 1)
VARIANTS = [{'p': 3}, {'q': 5}, {'p': 4, 'q': -1}]


def solve(p, q):
    return -q, p


def check(p, q):
    xs = [Fraction(k, 8) for k in range(-160, 161)]
    good = [x for x in xs if abs(2 * p - 2 * x) + abs(x + q) == 2 * p + q - x]
    assert len(good) == 8 * (good[-1] - good[0]) + 1     # no gaps
    return good[0], good[-1]
