"""ข้อ 29 — Pineapple 3, durian 7, mango 4, banana 2, grapes 8: 56 + 6 − 4.

``check`` tries all numbers; t is the 9 and e the 8."""
from itertools import permutations

PARAMS = {'t': 9, 'e': 8}
ANSWER = 58
VARIANTS = [{'t': 6, 'e': 7}]


def solve(t=9, e=8):
    pine = t // 3
    durian = 1 + 2 * pine
    mango = e - durian + pine
    banana = (pine + durian - mango) // 3
    grape = 2 * banana + mango
    return durian * grape + banana * pine - mango


def check(t=9, e=8):
    found = {d * g + b * p - m for g, b, m, d, p in permutations(range(1, 10), 5) if g - b - b == m and d - p - p == 1 and p + p + p == t and d - p + m == e and g + b == p + d}
    return found.pop() if len(found) == 1 else None

