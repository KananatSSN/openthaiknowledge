"""ข้อ 9 — flour 5k and butter 2k: (5k + 400)/2k = 11/4 gives k = 800, so 1600 g of butter.

The answer is the butter. ``check`` tries amounts."""

from fractions import Fraction

PARAMS = {'r1': (5, 2), 'add': 400, 'r2': (11, 4)}
ANSWER = 1600
VARIANTS = [{'add': 200}, {'r2': (3, 1)}, {'r1': (2, 1), 'r2': (5, 2), 'add': 300}]


def solve(r1=(5, 2), add=400, r2=(11, 4)):
    k = Fraction(add * r2[1], r2[0] * r1[1] - r2[1] * r1[0])
    v = r1[1] * k
    return int(v) if v.denominator == 1 else float(v)


def check(r1=(5, 2), add=400, r2=(11, 4)):
    return next((r1[1] * k for k in range(1, 10 ** 5) if (r1[0] * k + add) * r2[1] == r2[0] * r1[1] * k), None)
