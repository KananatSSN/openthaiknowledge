"""ข้อ 13 — A beam with a weight at each datum balances where Σ(x − b) = 0: at the arithmetic mean. (The key has the median, where the numbers on both sides are equal, not the turning.)

``check`` finds the balance point of several sets and compares the five averages."""
from math import prod

PARAMS = {'rule': 'turning'}                    # what is equal on the two sides: the turning, or the number of data
ANSWER = '3'
VARIANTS = [{'rule': 'number'}]


def solve(rule='turning'):
    return '3' if rule == 'turning' else '2'


def check(rule='turning'):
    ok = {'1', '2', '3', '4', '5'}
    for x in ((2, 2, 3, 7, 11), (1, 4, 5, 5, 20), (3, 3, 4, 8, 9)):
        lo, hi = 0.0, 50.0
        for _ in range(100):
            b = (lo + hi) / 2
            left, right = (sum(b - v for v in x if v < b), sum(v - b for v in x if v > b)) if rule == 'turning' \
                else (sum(v < b for v in x), sum(v >= b for v in x))
            lo, hi = (b, hi) if left < right else (lo, b)
        s, n = sorted(x), len(x)
        for i, v in enumerate((max(s, key=s.count), s[n // 2], sum(x) / n, prod(x) ** (1 / n), n / sum(1 / v for v in x)), 1):
            if abs(v - lo) > 1e-6:
                ok.discard(str(i))
    return ', '.join(sorted(ok))
