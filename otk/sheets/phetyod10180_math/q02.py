"""ข้อ 2 — a = (5/4)⁻² and b = (5/4)³, so a = b^(−2/3) and the value is 3^(−2/3).

``check`` computes with logarithms."""
from math import log

PARAMS = {'m': 3}
ANSWER = 3 ** (-2 / 3)
VARIANTS = [{'m': 2}]


def solve(m=3):
    return m ** (-2 / 3)


def check(m=3):
    return (16 / 25) ** (log(m) / log(125 / 64))
