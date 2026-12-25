"""ข้อ 6 — 25 numbers in a row, −12 to 12 round the mean, are closest: 2(1² + … + 12²)/25 = 52.

``n`` is the 25; for an even n the mean itself is left out. ``check`` builds sets of different distances with the sum 0."""
from fractions import Fraction

PARAMS = {'n': 25}
ANSWER = 52
VARIANTS = [{'n': 4}, {'n': 7}, {'n': 10}]


def solve(n):
    m = n // 2
    return Fraction(m * (m + 1) * (2 * m + 1), 3 * n)


def check(n):
    m = n // 2 + 2
    best = [{0: 0}] + [{} for _ in range(n)]              # best[k][sum] = the least sum of squares of k distances
    for d in range(-m, m + 1):
        for k in range(n - 1, -1, -1):
            for s, v in best[k].items():
                if v + d * d < best[k + 1].get(s + d, 10 ** 9):
                    best[k + 1][s + d] = v + d * d
    return Fraction(best[n][0], n)
