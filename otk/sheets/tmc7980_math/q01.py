"""ข้อ 1 — 42025 = 205², 38025 = 195², 34225 = 185², 27225 = 165², but 31625 lies between 177² and 178².

``check`` takes whole square roots; last is the last number."""
from math import isqrt

PARAMS = {'last': 27225}
ANSWER = (31625,)
VARIANTS = [{'last': 27325}]


def solve(last=27225):
    # a square that ends in 25 is (10k + 5)² = 100k(k + 1) + 25
    return tuple(n for n in (42025, 38025, 34225, 31625, last) if all(100 * k * (k + 1) + 25 != n for k in range(30)))


def check(last=27225):
    return tuple(n for n in (42025, 38025, 34225, 31625, last) if isqrt(n) ** 2 != n)
