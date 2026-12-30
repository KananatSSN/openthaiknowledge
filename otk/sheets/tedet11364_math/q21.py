"""ข้อ 21 — Every 32 m: 8 · 7 trees. The answer is the option number.

``check`` tries the distances; o lists the options."""
from math import gcd

PARAMS = {'o': (1170, 1620, 1890, 2520, 2880)}
ANSWER = 4
VARIANTS = [{'o': (2520, 1620, 1890, 1170, 2880)}]


def solve(o=(1170, 1620, 1890, 2520, 2880)):
    g = gcd(224, 192)
    return o.index((224 // g + 1) * (192 // g + 1) * 45) + 1


def check(o=(1170, 1620, 1890, 2520, 2880)):
    trees = min((224 // d + 1) * (192 // d + 1) for d in range(1, 193) if 224 % d == 0 and 192 % d == 0)
    return next(k for k, n in enumerate(o, 1) if n / 45 == trees)

