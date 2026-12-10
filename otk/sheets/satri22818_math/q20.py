"""ข้อ 20 — shop ก sells at 90% of 240 = 216 and shop ข at 4/5 of 260 = 208: ข is 8 baht cheaper (option 3).

The answer is (cheaper shop, baht). ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': (240, 10), 'b': (260, (4, 5))}
ANSWER = ("ข", 8)
VARIANTS = [{'a': (240, 15)}, {'b': (250, (4, 5))}, {'a': (200, 5)}]


def solve(a=(240, 10), b=(260, (4, 5))):
    pa = Fraction(a[0] * (100 - a[1]), 100)
    pb = b[0] * Fraction(*b[1])
    d = pa - pb
    v = abs(d)
    return ("ข" if d > 0 else "ก", int(v) if v.denominator == 1 else float(v))


def check(a=(240, 10), b=(260, (4, 5))):
    pa = a[0] - a[0] * a[1] / 100
    pb = b[0] * b[1][0] / b[1][1]
    v = abs(pa - pb)
    return ("ข" if pb < pa else "ก", int(round(v)) if abs(v - round(v)) < 1e-9 else v)
