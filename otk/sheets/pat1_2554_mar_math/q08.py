"""ข้อ 8 — the line meets the circle at (0, 2) and (−3, −1). (0, 2) is on the axis, so it is the vertex: (y − 2)² = −3x, focus (−¾, 2), and
a + b = 5/4.

The axis is y = ``k``. ``check`` uses the focus and directrix."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = Fraction(5, 4)
VARIANTS = [{'k': 0}, {'k': 1}, {'k': 3}]


def solve(k):
    c = Fraction((2 - k) ** 2 - (-1 - k) ** 2, 4 * 3)     # (y − k)² = 4c(x − h) at both points
    h = -Fraction((2 - k) ** 2) / (4 * c)
    return h + c + k


def check(k):
    points = [(x, x + 2) for x in range(-9, 10) if x * x + (x + 2) ** 2 + 6 * x - 4 * (x + 2) + 4 == 0]
    assert points == [(-3, -1), (0, 2)]
    # focus (a, k), directrix x = d: (x − a)² + (y − k)² = (x − d)²
    P, Q = (2 - k) ** 2, (-1 - k) ** 2
    gap = Fraction(Q - P, 6)                              # d − a
    a = (P / gap - gap) / 2
    assert (-3 - a) ** 2 + Q == (-3 - a - gap) ** 2 and a * a + P == (a + gap) ** 2
    return a + k
