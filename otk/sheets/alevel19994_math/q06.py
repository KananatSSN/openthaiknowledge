"""ข้อ 6 — 64^(5/9) = 2^(10/3) = 8·∛2 ≈ 10.08, so the largest whole number below it is 10.

``check`` compares n⁹ with 64⁵."""
import math

PARAMS = {'base': 64, 'top': 5, 'bottom': 9}
ANSWER = 10
VARIANTS = [{'top': 4}, {'base': 32}, {'top': 7}]


def solve(base=64, top=5, bottom=9):
    return math.ceil(2 ** (math.log2(base) * top / bottom)) - 1


def check(base=64, top=5, bottom=9):
    n = 0
    while (n + 1) ** bottom < base ** top:
        n += 1
    return n
