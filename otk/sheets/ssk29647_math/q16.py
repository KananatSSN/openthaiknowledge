"""ข้อ 1.16 — 6 × 10⁴ ÷ (2 × 10¹²) = 3 × 10⁻⁸.

The answer is (A, n). ``check`` uses exact fractions and counts powers of ten."""

from fractions import Fraction

PARAMS = {'num': (6, 4), 'd1': (4, 2), 'd2': (5, 9)}
ANSWER = (3, -8)
VARIANTS = [{'num': (9, 4)}, {'d2': (5, 10)}, {'d1': (8, 3)}]
NOTE = '0.5 × 10¹⁰ is written as 5 × 10⁹.'


def solve(num=(6, 4), d1=(4, 2), d2=(5, 9)):
    import math
    v = num[0] / (d1[0] * d2[0]) * 10 ** (num[1] - d1[1] - d2[1] + 0)
    n = math.floor(math.log10(v))
    A = round(v / 10 ** n, 9)
    return (int(A) if A == int(A) else A, n)


def check(num=(6, 4), d1=(4, 2), d2=(5, 9)):
    v = Fraction(num[0] * 10 ** max(0, num[1]), d1[0] * 10 ** d1[1] * d2[0] * 10 ** d2[1])
    n = 0
    while v >= 10:
        v /= 10
        n += 1
    while v < 1:
        v *= 10
        n -= 1
    return (int(v) if v.denominator == 1 else float(v), n)
