"""ข้อ 71 — Multiplying by x² − 4: 7x² − 9x − 36 = 0, whose roots 3 and −12/7 are allowed; 7(a + b) = 9.

10/(x² − 4) + n/(2 − x) + 7 = 0. ``check`` finds the roots and tests the printed equation."""
import math

PARAMS = {'n': 9}
ANSWER = 9
VARIANTS = [{'n': 5}, {'n': 12}, {'n': 1}]


def solve(n=9):
    return n


def check(n=9):
    c = 10 - 2 * n - 28                          # 7x² − nx + c = 0
    d = math.sqrt(n * n - 28 * c)
    roots = ((n + d) / 14, (n - d) / 14)
    for x in roots:
        assert abs(10 / (x * x - 4) + n / (2 - x) + 7) < 1e-9
    return 7 * sum(roots)
