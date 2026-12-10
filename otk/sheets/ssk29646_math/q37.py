"""ข้อ 2.2 — (k³ − 1)/(k³ + 1) factors as (k − 1)(k² + k + 1)/((k + 1)(k² − k + 1)) and both parts telescope; with the factor 30 the
value is 1/5555.

The answer is the value. ``check`` multiplies the terms exactly."""

from fractions import Fraction

PARAMS = {'k': 30, 'top': 99}
ANSWER = 1 / 5555
VARIANTS = [{'top': 9}, {'top': 19}, {'k': 1}]
TOL = 1e-15


def solve(k=30, top=99):
    # Π_{n=2}^{top} (n³ − 1) / Π_{n=3}^{top+1} (n³ + 1)
    # = [Π (n − 1)/(n + 1)] · [Π (n² + n + 1)/(n² − n + 1)] shifted, telescoping to:
    num = Fraction(1)
    lo = 2
    p1 = Fraction(1 * 2, top * (top + 1))                     # Π_{n=2}^{top} (n − 1)/(n + 1)
    p2 = Fraction(top * top + top + 1, 3)                     # Π_{n=2}^{top} (n² + n + 1)/(n² − n + 1)
    prod_ratio = p1 * p2                                      # Π_{n=2}^{top} (n³ − 1)/(n³ + 1)
    v = k * prod_ratio * (2 ** 3 + 1) / ((top + 1) ** 3 + 1)
    del num, lo
    return float(v)


def check(k=30, top=99):
    num = 1
    for n in range(2, top + 1):
        num *= n ** 3 - 1
    den = 1
    for n in range(3, top + 2):
        den *= n ** 3 + 1
    return float(Fraction(k * num, den))
