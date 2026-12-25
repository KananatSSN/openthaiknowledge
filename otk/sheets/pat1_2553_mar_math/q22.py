"""ข้อ 22 — to base 7 the logarithms are 7⁷, 77, 7·log₇ 77 ≈ 15.6 and 49·log₇ 77 ≈ 109: C < B < D < A.

7 is ``p`` and 77 is 11p. The answer is the order. ``check`` compares the whole numbers themselves."""
import math

PARAMS = {'p': 7}
ANSWER = 'CBDA'
VARIANTS = [{'p': 2}, {'p': 3}, {'p': 5}]


def solve(p):
    L = math.log(11 * p, p)
    logs = {'A': p ** p, 'B': 11 * p, 'C': p * L, 'D': p * p * L}
    return ''.join(sorted(logs, key=logs.get))


def check(p):
    q = 11 * p
    values = {'A': p ** p ** p, 'B': p ** q, 'C': q ** p, 'D': (q ** p) ** p}
    return ''.join(sorted(values, key=values.get))
