"""ข้อ 24 — 91 − 87 = 4.

``check`` tries all cards; t is the tens digit 9 of the first number."""
from itertools import permutations

PARAMS = {'t': 9}
ANSWER = 16
VARIANTS = [{'t': 8}]


def solve(t=9):
    # the smallest units digit above, the next tens digit and the largest digit left below
    return 1 + (t - 1) + max(set(range(2, 10)) - {t, t - 1})


def check(t=9):
    best = min((10 * t + a - 10 * b - c, a + b + c) for a, b, c in permutations([d for d in range(1, 10) if d != t], 3) if 10 * t + a > 10 * b + c)
    return best[1]

