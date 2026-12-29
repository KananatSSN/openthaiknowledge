"""ข้อ 23 — u² ≤ 2u with u = log₂ x gives 0 ≤ u ≤ 2, so x runs from 1 to 4 and 2b − a = 7.

``power`` is the power of x on the right. ``check`` tests the inequality on a fine grid of x."""
from math import log2

PARAMS = {'power': 2}
ANSWER = 7
VARIANTS = [{'power': 3}, {'power': 1}]


def solve(power=2):
    return 2 * 2 ** power - 1


def check(power=2):
    good = [i / 64 for i in range(1, 64 * 40) if log2(i / 64) ** 2 <= log2((i / 64) ** power) + 1e-12]
    return 2 * good[-1] - good[0]
