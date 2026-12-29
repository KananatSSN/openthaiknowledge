"""ข้อ 4 — (√3 − 1)⁻² = 1/(4 − 2√3) = 1 + √3/2 = 1.866…, an irrational number above 1.8.

The answer gives the kind of number and its side of the bound. ``check`` tests whether the number solves an equation with whole
coefficients that has a rational root, and compares with decimals."""
import math
from fractions import Fraction

PARAMS = {'inside': 3, 'bound': 1.8}
ANSWER = 'อตรรกยะ มากกว่า'
VARIANTS = [{'bound': 1.9}, {'inside': 4, 'bound': 0.5}]


def solve(inside=3, bound=1.8):
    value = (math.sqrt(inside) - 1) ** -2
    kind = 'ตรรกยะ' if math.isqrt(inside) ** 2 == inside else 'อตรรกยะ'
    return f"{kind} {'มากกว่า' if value > bound else 'น้อยกว่า'}"


def check(inside=3, bound=1.8):
    # x = (s + 1)²/(n − 1)² is a root of x² − px + q with p = 2(n + 1)/(n − 1)², q = 1/(n − 1)²
    n = inside
    p, q = Fraction(2 * (n + 1), (n - 1) ** 2), Fraction(1, (n - 1) ** 2)
    d = p * p - 4 * q
    square = math.isqrt(d.numerator * d.denominator) ** 2 == d.numerator * d.denominator
    x = (float(p) + math.sqrt(d)) / 2
    return ('ตรรกยะ' if square else 'อตรรกยะ') + (' มากกว่า' if x > bound else ' น้อยกว่า')
