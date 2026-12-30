"""ข้อ 28 — a = √20 − 4 and b = √19 − 4: 3a² − 4b² = −32 − 24√20 + 32√19 = −8(3a − 4b), so the value is 8.

``check`` evaluates with 60 digits; n is the 20, with n − 1 in the place of 19."""
from fractions import Fraction
from math import isqrt

PARAMS = {'n': 20}
ANSWER = 8
VARIANTS = [{'n': 30}]


def solve(n=20):
    # a and b are roots of t² + 2wt = n − w² and (n − 1) − w², w the whole part; 3(n − w²) = 4(n − 1 − w²) for n = 20
    w = int((n - 1) ** 0.5)
    rest = 3 * (n - w * w) - 4 * (n - 1 - w * w)
    a, b = n ** 0.5 - w, (n - 1) ** 0.5 - w
    return round(abs(rest / (3 * a - 4 * b) - 2 * w), 6)


def check(n=20):
    s = 10 ** 60

    def part(v):
        r = Fraction(isqrt(v * s * s), s)
        return r - int(r)
    a, b = part(n), part(n - 1)
    return round(float(abs((3 * a * a - 4 * b * b) / (3 * a - 4 * b))), 6)
