"""ข้อ 28 — a² + b² takes the values 26, 29, 32, 34, 36, 37, 40, 41 and 45.

``check`` measures between all dots; m is the 7."""
from math import dist

PARAMS = {'m': 7}
ANSWER = 9
VARIANTS = [{'m': 6}]


def solve(m=7):
    return len({a * a + b * b for a in range(8) for b in range(6)} & set(range(26, m * m)))


def check(m=7):
    p = [(x, y) for x in range(8) for y in range(6)]
    return len({round(d, 9) for a in p for b in p if 5 + 1e-9 < (d := dist(a, b)) < m - 1e-9})

