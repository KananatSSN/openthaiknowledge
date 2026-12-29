"""ข้อ 28 — √2/7 = 2 · 3/x̄, so x̄ = 42/√2.

``check`` halves for the mean of five numbers with variance 9."""
from math import sqrt

PARAMS = {'times': 2, 'var': 9}
ANSWER = 29.698484809834994
VARIANTS = [{'times': 1}, {'var': 4}]


def solve(times=2, var=9):
    return times * sqrt(var) * 7 / sqrt(2)


def check(times=2, var=9):
    def cv(data):
        m = sum(data) / len(data)
        return sqrt(sum((x - m) ** 2 for x in data) / len(data)) / m
    goal = cv([5, 8, 6, 7, 9])
    step = sqrt(var / 2)
    lo, hi = 3 * step, 1000.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if times * cv([m - 2 * step, m - step, m, m + step, m + 2 * step]) > goal else (lo, m)
    return lo
