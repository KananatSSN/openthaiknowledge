"""ข้อ 20 — The gcd divides 543 = 3 · 181, so 181 must divide 2023 + n: n = 149 with the digit sum 14.

``check`` computes the gcds; b is the 2566."""
from math import gcd

PARAMS = {'b': 2566}
ANSWER = 14
VARIANTS = [{'b': 2510}]


def solve(b=2566):
    d = b - 2023
    n = min((-2023) % k or k for k in range(181, d + 1) if d % k == 0)
    return sum(map(int, str(n)))


def check(b=2566):
    n = 1
    while gcd(2023 + n, b + n) <= 180:
        n += 1
    return sum(map(int, str(n)))
