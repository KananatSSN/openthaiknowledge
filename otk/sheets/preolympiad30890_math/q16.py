"""ข้อ 16 — Subtracting gives 3y = 9, so the lines meet at (7, 3).

x + y = s, x − 2y = d. ``check`` walks along the first line."""
from fractions import Fraction

PARAMS = {'s': 10, 'd': 1}
ANSWER = (7, 3)
VARIANTS = [{'d': 4}, {'s': 12, 'd': -3}, {'s': 5, 'd': 11}]


def solve(s=10, d=1):
    y = Fraction(s - d, 3)
    return (s - y, y)


def check(s=10, d=1):
    return next((x, s - x) for x in range(-100, 101) if x - 2 * (s - x) == d)
