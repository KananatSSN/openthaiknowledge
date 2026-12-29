"""ข้อ 26 — a^(logₐ n + 1) = an, and the sum of an has no limit for any a > 0.

``check`` compares blocks of terms for bases on both sides of 1."""
from math import log

PARAMS = {'p': 1}                               # logₐ nᵖ
ANSWER = '2'
VARIANTS = [{'p': -2}]


def solve(p=1):
    return '1' if p < -1 else '2'


def check(p=1):
    def shrinks(a):
        block = [sum(a ** (p * log(n) / log(a) + 1) for n in range(2 ** k, 2 ** (k + 1))) for k in range(4, 10)]
        return all(y < 0.8 * x for x, y in zip(block, block[1:]))
    low, high = {shrinks(a) for a in (0.3, 0.8)}, {shrinks(a) for a in (1.5, 4)}
    return {(True, True): '1', (False, False): '2', (True, False): '3', (False, True): '4'}[low.pop(), high.pop()]
