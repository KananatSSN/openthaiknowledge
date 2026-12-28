"""ข้อ 12 — (1/2 − 3/4)/5 = (−1/4)/5 = −1/20.

(1/p − q/r)/d. ``check`` clears denominators first."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 3, 'r': 4, 'd': 5}
ANSWER = Fraction(-1, 20)
VARIANTS = [{'d': 3}, {'p': 3, 'q': 1}, {'q': 5, 'r': 6, 'd': -2}]


def solve(p=2, q=3, r=4, d=5):
    return (Fraction(1, p) - Fraction(q, r)) / d


def check(p=2, q=3, r=4, d=5):
    return (r - p * q) / (p * r * d)
