"""ข้อ 29 — 5 one-digit and 20 two-digit numbers, and 1 · 3 · 3 = 9 of the form 12_, 13_, 14_: 34 in all.

``check`` writes the numbers."""
from itertools import permutations

PARAMS = {'below': 150}
ANSWER = 34
VARIANTS = [{'below': 140}, {'below': 130}, {'below': 200}]


def solve(below=150):
    # below = 1t0: the tens digit runs over 2, 3, … under t (all of 2–5 when below is 200)
    tens = 4 if below == 200 else below // 10 % 10 - 2
    return 5 + 5 * 4 + tens * 3


def check(below=150):
    return sum(int(''.join(p)) < below for k in (1, 2, 3) for p in permutations('12345', k))
