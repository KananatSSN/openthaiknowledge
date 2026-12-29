"""ข้อ 2 — (1/3 − 3)/(√3 − 1/√3) = (−8/3)/(2/√3) = −4√3/3.

``check`` uses 1/n − n = −(√n − 1/√n)(√n + 1/√n)."""
import math

PARAMS = {'n': 3}
ANSWER = -4 * 3 ** 0.5 / 3
VARIANTS = [{'n': 2}, {'n': 5}, {'n': 7}]


def solve(n=3):
    return (1 / n - n) / (math.sqrt(n) - math.sqrt(1 / n))


def check(n=3):
    return -(n + 1) * math.sqrt(n) / n
