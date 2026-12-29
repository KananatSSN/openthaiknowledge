"""ข้อ 5 — With L = log₂x: 2L + 24/L + 6 = 20, L² − 7L + 12 = 0, so x = 8 or 16.

``check`` tests the printed equation at the powers of 2 with half-integer exponents; c is the factor on the right."""
from math import isqrt, log

PARAMS = {'c': 40}
ANSWER = '{8, 16}'
VARIANTS = [{'c': 44}]


def solve(c=40):
    # L² − (c/4 − 3)L + 12 = 0
    s = c // 4 - 3
    root = isqrt(s * s - 48)
    return '{' + ', '.join(str(2 ** ((s + e * root) // 2)) for e in (-1, 1)) + '}'


def check(c=40):
    found = []
    for k in range(-40, 41):
        if k:
            x = 2 ** (k / 2)
            left = 3 * log(x ** (2 / 3)) / log(2) + 6 * log(16 * x) / log(x)
            if abs(left - c * log(27) / log(x) * log(x ** (1 / 3)) / log(9)) < 1e-9:
                found.append(f'{x:g}')
    # a quadratic in L has no more than two solutions
    assert len(found) == 2
    return '{' + ', '.join(found) + '}'
