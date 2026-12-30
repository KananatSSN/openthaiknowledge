"""ข้อ 102 — sin θ/(1 + sin θ) = 1/4 gives sin θ = 1/3, cos θ = √8/3 and the sum √8/(3 − √8) = 8 + 6√2.

``check`` adds both series up; v is the value 1/4."""
from math import cos, pi, sin, sqrt

PARAMS = {'v': 1 / 4}
ANSWER = 8 + 6 * 2 ** 0.5
VARIANTS = [{'v': 1 / 3}]


def solve(v=1 / 4):
    s = v / (1 - v)
    c = sqrt(1 - s * s)
    return c / (1 - c)


def check(v=1 / 4):
    lo, hi = 0.0, pi / 2
    for _ in range(60):
        t = (lo + hi) / 2
        s, power, total = sin(t), sin(t), 0
        for _ in range(3000):
            total += power
            power *= -s
        lo, hi = (t, hi) if total < v else (lo, t)
    c, power, total = cos(lo), cos(lo), 0
    for _ in range(5000):
        total += power
        power *= c
    return total
