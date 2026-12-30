"""ข้อ 12 — The digits are 4, one of 0, 6 and one of 2, 8: 2 · 4 + 2 · 6 = 20 numbers.

``check`` tests all three-digit numbers; d is the divisor."""
from itertools import permutations

PARAMS = {'d': 6}
ANSWER = 20
VARIANTS = [{'d': 4}]


def solve(d=6):
    return sum(p[0] > 0 and (100 * p[0] + 10 * p[1] + p[2]) % d == 0 for p in permutations((0, 2, 4, 6, 8), 3))


def check(d=6):
    return sum(n % d == 0 and len(set(str(n))) == 3 and all(int(c) % 2 == 0 for c in str(n)) for n in range(100, 1000))
