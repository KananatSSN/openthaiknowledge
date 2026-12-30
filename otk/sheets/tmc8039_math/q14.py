"""ข้อ 14 — 9 = 7²ᵃ and 28 = 7¹⁺ᵇ, so x = (1 + b)/(2a).

``check`` compares the value of x with each option; target is the 28."""
from math import log

PARAMS = {'target': 28}
ANSWER = 1
VARIANTS = [{'target': 32}]


def solve(target=28):
    # 7ᵏ · 4ᵐ as k + mb
    k, m, n = 0, 0, target
    while n % 7 == 0:
        n, k = n // 7, k + 1
    while n % 4 == 0:
        n, m = n // 4, m + 1
    return 1 if n == 1 and (k, m) == (1, 1) else 5


def check(target=28):
    a, b, x = log(3) / log(7), log(4) / log(7), log(target) / log(9)
    values = ((1 + b) / (2 * a), 7 * b / a ** 2, (b - a) / 2, 2 * a / (b + 1))
    for k, v in enumerate(values, 1):
        if abs(v - x) < 1e-9:
            return k
    return 5

