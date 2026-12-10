"""ข้อ 14 — the numbers 1 to 12 add to 78, so 6 regions with equal sums have 78 ÷ 6 = 13 each (option 3); cutting the face with parallel lines gives 12+1, 11+2, …, 7+6.

The answer is the common sum when the numbers 1…n are split into k groups with equal sums. ``check`` searches for such a split by backtracking and, when it finds one, reports its group sum."""

from fractions import Fraction

PARAMS = {'n': 12, 'k': 6}
ANSWER = 13
VARIANTS = [{'k': 3}, {'k': 2}, {'n': 11}]


def solve(n=12, k=6):
    v = Fraction(n * (n + 1), 2 * k)
    return int(v) if v.denominator == 1 else float(v)


def check(n=12, k=6):
    total = n * (n + 1) // 2
    for target in range(1, total + 1):
        if target * k != total:
            continue
        bins = [0] * k
        def place(x):
            if x == 0:
                return True
            for i in range(k):
                if bins[i] + x <= target:
                    bins[i] += x
                    if place(x - 1):
                        return True
                    bins[i] -= x
                if bins[i] == 0:
                    break
            return False
        if place(n):
            return target
    return None
