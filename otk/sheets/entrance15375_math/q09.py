"""ข้อ 9 — 0 < log₂|x − 2| ≤ 2 means 1 < |x − 2| ≤ 4: [−2, 1) ∪ (3, 6], with the even numbers −2, 0, 4, 6.

``check`` puts even numbers into the inequality as printed."""
from math import log

PARAMS = {'c': 2, 'right': 2}
ANSWER = 4
VARIANTS = [{'right': 4}, {'c': 3}]


def solve(c=2, right=2):
    top = 2 ** (2 ** (right // 2))      # (√2)^right = 2^(right/2)
    return sum(1 < abs(x - c) <= top for x in range(c - top, c + top + 1) if x % 2 == 0)


def check(c=2, right=2):
    count = 0
    for x in range(-60, 61, 2):
        if x != c and log(abs(x - c)) > 0:
            count += log(log(abs(x - c)) / log(2)) / log(2 ** 0.5) <= right + 1e-9
    return count
