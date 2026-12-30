"""ข้อ 25 — 11 + 13 + 15 + 17 = 56, and 19 more are too many.

``check`` lays all figures from the first; m is the 70 matches."""
PARAMS = {'m': 70}
ANSWER = 8
VARIANTS = [{'m': 100}]


def solve(m=70):
    n = 4
    while m >= 2 * (n + 1) + 1:
        n += 1
        m -= 2 * n + 1
    return n


def check(m=70):
    # the first n figures take n(n + 2) matches
    every = 4 * 6 + m
    return max(n for n in range(4, 50) if n * (n + 2) <= every)

