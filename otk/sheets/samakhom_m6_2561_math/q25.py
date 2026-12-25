"""ข้อ 25 — the ways are the factor pairs of one parity: 15 = 1·15 = 3·5 is the first with two (4² − 1² and 8² − 7²).

``k`` is the 2 ways. ``check`` lists differences of squares."""
from collections import Counter

PARAMS = {'k': 2}
ANSWER = 15
VARIANTS = [{'k': 1}, {'k': 3}, {'k': 4}]


def solve(k):
    n = 1
    while sum(n % d == 0 and (d + n // d) % 2 == 0 for d in range(1, n + 1) if d * d < n) != k:
        n += 1
    return n


def check(k):
    ways = Counter(a * a - b * b for a in range(1, 300) for b in range(1, a))
    return min(n for n, c in ways.items() if c == k and n < 599)       # 300² − 299² is the first one left out
