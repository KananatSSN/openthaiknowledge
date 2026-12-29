"""ข้อ 10 — Re z = 12 and |z| − Im z = 9 give 144 + y² = (y + 9)², so y = 7/2.

The right side is a + ci. ``check`` bisects |z| − y = c."""
from fractions import Fraction

PARAMS = {'a': 12, 'c': 9}
ANSWER = Fraction(7, 2)
VARIANTS = [{'a': 5, 'c': 1}, {'c': 18}, {'a': 8, 'c': 4}]


def solve(a=12, c=9):
    return Fraction(a * a - c * c, 2 * c)


def check(a=12, c=9):
    lo, hi = -500.0, 500.0
    for _ in range(100):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if abs(complex(a, y)) - y > c else (lo, y)
    return (lo + hi) / 2
