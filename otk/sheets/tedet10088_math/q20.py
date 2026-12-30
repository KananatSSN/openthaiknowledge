"""ข้อ 20 — A packs 3 and B packs 8 bags in a minute, together 30.

``check`` finds the speeds by trying; t is the 5 minutes."""
from fractions import Fraction

PARAMS = {'t': 5}
ANSWER = 200
VARIANTS = [{'t': 4}]


def solve(t=5):
    s2 = Fraction(100, t)                    # 4A + B, and 3A + 2B = 25
    a = (2 * s2 - 25) / 5
    b = s2 - 4 * a
    return Fraction(6000) / (2 * a + 3 * b)


def check(t=5):
    a, b = next((Fraction(i, 5), Fraction(j, 5)) for i in range(200) for j in range(200) if 3 * i + 2 * j == 125 and (4 * i + j) * t == 500)
    return 100 / (2 * a + 3 * b) * 60

