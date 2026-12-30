"""ข้อ 27 — The three surfaces add to 7/6 of xy + yz + zx = 5184, and 2 · 5184 = 10368. The answer is the option number.

``check`` finds the edges by trying; p lists the surfaces."""
from fractions import Fraction

PARAMS = {'p': (2016, 2160, 1872)}
ANSWER = 5
VARIANTS = [{'p': (504, 540, 468)}]


def solve(p=(2016, 2160, 1872)):
    return {10368: 5, 9216: 4}.get(sum(p) * 12 // 7)


def check(p=(2016, 2160, 1872)):
    S = sum(p) * 6 // 7
    for x in range(2, 121, 2):
        for y in range(2, 121, 2):
            z = Fraction(S - x * y, x + y)
            if z <= 0:
                continue
            a, b, c = Fraction(x, 2), Fraction(y, 2), z / 2
            d = Fraction(2, 3)
            if (2 * (a * b + (a + b) * c * d), 2 * (a * c + (a + c) * b * d), 2 * (b * c + (b + c) * a * d)) == p:
                return {8912: 1, 8916: 2, 9212: 3, 9216: 4, 10368: 5}.get(2 * S)
    return None

