"""ข้อ 19 — p²⁰²³(1 + p) is a square only when p(p + 1) is one, but that lies between p² and (p + 1)²: no such p.

``check`` tests p below 100 with exact roots; e is the smaller exponent and the answer counts p below 100."""
from math import isqrt

PARAMS = {'e': 2023}
ANSWER = 0
VARIANTS = [{'e': 2022}]


def solve(e=2023):
    # an even exponent needs p + 1 = k² below 101
    return 0 if e % 2 else len([k for k in range(2, 11) if k * k - 1 < 100])


def check(e=2023):
    return sum(isqrt(n) ** 2 == n for n in (p ** e + p ** (e + 1) for p in range(1, 100)))

