"""ข้อ 1.10 — m = 9/4 − 1 = 5/4 and n = 1 + (4/5)/8 = 11/10, so m ÷ n = 25/22 = 1 3/22 and xʸ + z = 1 + 22 = 23.

The answer is xʸ + z. ``check`` uses floats and searches the denominator."""

from fractions import Fraction

PARAMS = {'m': ((9, 4), (1, 2), (1, 2)), 'n': ((4, 5), (7, 2), (7, 16))}
ANSWER = 23
VARIANTS = [{'n': ((3, 5), (7, 2), (7, 16))}, {'m': ((11, 4), (1, 2), (1, 2))}, {'n': ((4, 5), (5, 2), (5, 16))}]
NOTE = 'm = 2¼ − (1 − ½)/(⅓ + ⅙); its pieces are encoded as (2¼, ½, ½).'


def solve(m=((9, 4), (1, 2), (1, 2)), n=((4, 5), (7, 2), (7, 16))):
    m_ = Fraction(*m[0]) - Fraction(*m[1]) / Fraction(*m[2])
    n_ = 1 + Fraction(*n[0]) / (Fraction(*n[1]) / Fraction(*n[2]))
    q = m_ / n_
    x = q.numerator // q.denominator
    rest = q - x
    return x ** rest.numerator + rest.denominator


def check(m=((9, 4), (1, 2), (1, 2)), n=((4, 5), (7, 2), (7, 16))):
    import math
    m_ = m[0][0] / m[0][1] - (m[1][0] / m[1][1]) / (m[2][0] / m[2][1])
    n_ = 1 + (n[0][0] / n[0][1]) / ((n[1][0] / n[1][1]) / (n[2][0] / n[2][1]))
    q = m_ / n_
    x = int(q)
    for z in range(1, 10 ** 4):
        y = round((q - x) * z)
        if abs((q - x) * z - y) < 1e-9 and math.gcd(y, z) == 1:
            return x ** y + z
    return None
