"""ข้อ 25 — The lines are parallel: (a − 2)/2 = 3/(−1).

``check`` looks for the a without a common point; k is the 3 of 3y."""
PARAMS = {'k': 3}
ANSWER = 16
VARIANTS = [{'k': 4}]


def solve(k=3):
    return (2 - 2 * k) ** 2


def check(k=3):
    # y = 2x - 3 in the first line leaves (a - 2 + 2k) x = 10 + 3k
    out = [a for a in range(-60, 61) if a - 2 + 2 * k == 0 and 10 + 3 * k != 0]
    return out[0] ** 2 if len(out) == 1 else None

