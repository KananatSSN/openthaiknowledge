"""ข้อ 14 — 2,700, 900, 300, 100 divides by 3 each time (option 2).

The answer is the 1-based option in which each term is the one before divided by k. ``check`` multiplies back instead."""

from fractions import Fraction

PARAMS = {'opts': [[1088, 544, 272, 136], [2700, 900, 300, 100], [5120, 1280, 320, 80], [7500, 1500, 300, 60]], 'k': 3}
ANSWER = 2
VARIANTS = [{'k': 2}, {'k': 4}, {'k': 5}]


def solve(opts=[[1088, 544, 272, 136], [2700, 900, 300, 100], [5120, 1280, 320, 80], [7500, 1500, 300, 60]], k=3):
    ok = [i + 1 for i, s in enumerate(opts) if all(Fraction(s[j], s[j + 1]) == k for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[1088, 544, 272, 136], [2700, 900, 300, 100], [5120, 1280, 320, 80], [7500, 1500, 300, 60]], k=3):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j + 1] * k == s[j] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None
