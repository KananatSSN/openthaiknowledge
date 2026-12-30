"""ข้อ 19 — p²⁰²²(1 + p) is a square only when p + 1 = k², p = (k − 1)(k + 1), so p = 3.

``check`` tests the primes below 300 with exact roots; e is the smaller exponent."""
from math import isqrt

PARAMS = {'e': 2022}
ANSWER = 1
VARIANTS = [{'e': 2023}]


def solve(e=2022):
    # an odd exponent would need p(p + 1) to be a square, which lies between p² and (p + 1)²
    return 1 if e % 2 == 0 else 0


def check(e=2022):
    count = 0
    for p in range(2, 300):
        if all(p % d for d in range(2, isqrt(p) + 1)):
            n = p ** e + p ** (e + 1)
            count += isqrt(n) ** 2 == n
    return count
