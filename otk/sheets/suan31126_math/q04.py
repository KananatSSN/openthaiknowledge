"""ข้อ 4 — A = 6325, B = 11880 and C = 2310, so B − A − C = 3245 (option 4); the other statements fail (B − A + C is 7865).

The answer is the true statement. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'items': ((5500, 15), (13500, -12), (2000, 31, 2))}
ANSWER = 4
VARIANTS = [{'items': ((5500, 15), (13500, -10), (2000, 31, 2))}, {'items': ((5000, 15), (13500, -12), (2000, 31, 2))}, {'items': ((5500, 20), (13500, -12), (2000, 31, 2))}]
NOTE = 'Variants change the prices so a different statement (or none, 0) holds.'


def solve(items=((5500, 15), (13500, -12), (2000, 31, 2))):
    A = Fraction(items[0][0] * (100 + items[0][1]), 100)
    B = Fraction(items[1][0] * (100 + items[1][1]), 100)
    C = items[2][0] * (100 + Fraction(items[2][1], items[2][2])) / 100
    sts = [A + C > B, 2 * A + 3 * C < B, B - A + C == 7765, B - A - C == 3245]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(items=((5500, 15), (13500, -12), (2000, 31, 2))):
    A = items[0][0] * (1 + items[0][1] / 100)
    B = items[1][0] * (1 + items[1][1] / 100)
    C = items[2][0] * (1 + items[2][1] / items[2][2] / 100)
    c = lambda x, y: abs(x - y) < 1e-6
    sts = [A + C - B > 0, B - 2 * A - 3 * C > 0, c(B - A + C, 7765), c(B - A - C, 3245)]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
