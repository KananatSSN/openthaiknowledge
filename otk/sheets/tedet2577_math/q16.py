"""ข้อ 16 — x = 4y.

``check`` tries whole numbers; r is the ratio 5 : 3."""
from fractions import Fraction

PARAMS = {'r': (5, 3)}
ANSWER = 7
VARIANTS = [{'r': (4, 2)}]


def solve(r=(5, 3)):
    x, y = r[0] + r[1], r[0] - r[1]
    return Fraction(3 * x + 2 * y, x - 2 * y)


def check(r=(5, 3)):
    x, y = next((x, y) for x in range(1, 50) for y in range(1, x) if (x + y) * r[1] == (x - y) * r[0])
    return (3 * x + 2 * y) / (x - 2 * y)

