"""ข้อ 22 — log₅ x·(1 + 1/3 + 1/9 + …) = (3/2)log₅ x = 3, so x = 5².

``check`` adds sixty terms at x."""
from math import log

PARAMS = {'s': 3}
ANSWER = 25
VARIANTS = [{'s': 4.5}]


def solve(s=3):
    return 5 ** (s * 2 / 3)


def check(s=3):
    for x in range(2, 1000):
        if abs(sum(log(x) / (3 ** k * log(5)) for k in range(60)) - s) < 1e-9:
            return x
