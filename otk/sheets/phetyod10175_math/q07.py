"""ข้อ 7 — |x − 3| = 1 gives 4 and 2; the exponent 2u − 4/u = 2 gives u = 2, −1, x = 9, 1/3: product 24.

``check`` tests all multiples of 1/3 up to 20."""
from math import log

PARAMS = {'c': 3}
ANSWER = 24
VARIANTS = [{'c': 4}]


def solve(c=3):
    return (c + 1) * (c - 1) * 3 ** 2 * 3 ** -1


def check(c=3):
    product = 1
    for k in range(1, 61):
        x = k / 3
        if x in (1, c):
            continue
        u = log(x) / log(3)
        if abs(abs(x - c) ** (2 * u - 4 / u) - (x - c) ** 2) < 1e-9 * (1 + (x - c) ** 2):
            product *= x
    return product
