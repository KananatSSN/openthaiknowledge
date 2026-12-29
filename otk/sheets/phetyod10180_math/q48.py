"""ข้อ 48 — A = {2, 1/8} from u² + 2u − 3 = 0; B = {1, 2} from t² − 6t + 8 = 0; the product of A ∪ B is 1/4.

The paper prints 2^(x + 1) in B; 2^(2x + 1) is meant. ``check`` tests the powers of 2."""
from math import isqrt, log

PARAMS = {'k': 3}
ANSWER = 1 / 4
VARIANTS = [{'k': 8}]


def solve(k=3):
    root = isqrt(1 + k)
    product = 1
    for x in {2.0 ** (-1 + root), 2.0 ** (-1 - root)} | {1.0, 2.0}:
        product *= x
    return product


def check(k=3):
    product = 1
    for e in range(-12, 13):
        x = 2.0 ** e
        in_a = abs((log(x) / log(2)) ** 2 + 8 * log(x) / log(16) - k) < 1e-9
        in_b = x < 100 and 2 ** (2 * x + 1) - 12 * 2 ** x + 16 == 0
        if in_a or in_b:
            product *= x
    return product
