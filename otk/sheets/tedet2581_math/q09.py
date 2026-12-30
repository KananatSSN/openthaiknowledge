"""ข้อ 9 — a = 1, b = 2 and the vertex is (−1/2, 7/4).

``check`` finds the lowest point by scanning; v is the 4."""
from fractions import Fraction

PARAMS = {'v': 4}
ANSWER = 3
VARIANTS = [{'v': 8}]


def solve(v=4):
    a, b = Fraction(v - 2, 2), Fraction(v + 2, 2) - 1
    return -a / 2 + 2 * (b - a * a / 4)


def check(v=4):
    a, b = next((a, b) for a in range(-20, 21) for b in range(-20, 21) if 1 - a + b == 2 and 1 + a + b == v)
    x = min((Fraction(i, 4) for i in range(-100, 101)), key=lambda x: x * x + a * x + b)
    return x + 2 * (x * x + a * x + b)

