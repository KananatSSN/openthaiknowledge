"""ข้อ 30 — 2^(−t/20) is 1/2 and then 1/8, so the times are 20 and 60 minutes, 40 apart.

``check`` halves an interval for each charge."""
import math

PARAMS = {'first': 50, 'second': 87.5, 'half': 20}
ANSWER = 40
VARIANTS = [{'first': 75}, {'second': 93.75}, {'first': 20, 'second': 80, 'half': 15}]


def solve(first=50, second=87.5, half=20):
    return half * math.log2((100 - first) / (100 - second))


def check(first=50, second=87.5, half=20):
    def time(p):
        lo, hi = 0.0, 1000.0
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if 100 * (1 - 2 ** (-mid / half)) < p else (lo, mid)
        return lo
    return time(second) - time(first)
