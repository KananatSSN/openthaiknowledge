"""ข้อ 37 — h + k = 2 and 2h + 12k = 17 give the centre (7/10, 13/10): (10x − 7)² + (10y − 13)² = 1258.

``check`` moves along the line to the point equally far from A and B; s is the sum x + y."""
from fractions import Fraction

PARAMS = {'s': 2}
ANSWER = '(10x − 7)² + (10y − 13)² = 1258'
VARIANTS = [{'s': 3}]


def solve(s=2):
    k10 = 17 - 2 * s
    h10 = 10 * s - k10
    return f'(10x − {h10})² + (10y − {k10})² = {(20 - h10) ** 2 + (20 + k10) ** 2}'


def check(s=2):
    def far(h, x, y):
        return (h - x) ** 2 + (s - h - y) ** 2
    h = next(Fraction(t, 10) for t in range(-300, 301) if far(Fraction(t, 10), 2, -2) == far(Fraction(t, 10), 3, 4))
    return f'(10x − {10 * h})² + (10y − {10 * (s - h)})² = {100 * far(h, 2, -2)}'
