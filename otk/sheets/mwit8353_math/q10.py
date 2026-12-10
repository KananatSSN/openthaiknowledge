"""ข้อ 10 — x⁻⁵y³z^(1/3) / (√(x⁴)·y⁻⁸·z⁴) = x⁻⁷y¹¹z^(−11/3): ab/c = (−7)(11)/(−11/3) = 21 (option 2).

The answer is ab/c. ``solve`` subtracts exponents exactly; ``check`` reads them back numerically from logs at three points.
"""

import math
from fractions import Fraction

PARAMS = {"num": (-5, 3, Fraction(1, 3)), "den": (2, -8, 4)}
ANSWER = 21
VARIANTS = [{"num": (1, 1, 1)}, {"den": (3, 2, 1)}, {"num": (-5, 3, Fraction(1, 2)), "den": (2, -8, 2)}]


def solve(num=(-5, 3, Fraction(1, 3)), den=(2, -8, 4)):
    a, b, c = (Fraction(n) - d for n, d in zip(num, den))
    r = a * b / c
    return int(r) if r.denominator == 1 else float(r)


def check(num=(-5, 3, Fraction(1, 3)), den=(2, -8, 4)):
    def f(x, y, z):
        return math.log(x ** float(num[0]) * y ** float(num[1]) * z ** float(num[2])
                        / (math.sqrt(x ** (2 * den[0])) * y ** float(den[1]) * z ** float(den[2])))
    a = f(math.e, 1, 1)
    b = f(1, math.e, 1)
    c = f(1, 1, math.e)
    r = Fraction(a * b / c).limit_denominator(1000)
    return int(r) if r.denominator == 1 else float(r)
