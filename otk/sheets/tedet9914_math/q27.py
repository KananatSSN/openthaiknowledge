"""ข้อ 27 — Both grow by 50 %.

``check`` computes with data; g is the 50."""
from statistics import mean, pstdev

PARAMS = {'g': 50}
ANSWER = 100
VARIANTS = [{'g': 20}]


def solve(g=50):
    return g + g


def check(g=50):
    d = [3, 7, 7, 8, 8, 14]
    new = [x * (1 + g / 100) for x in d] * 5
    return round(100 * (mean(new) / mean(d) - 1) + 100 * (pstdev(new) / pstdev(d) - 1), 6)

