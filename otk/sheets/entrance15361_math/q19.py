"""ข้อ 19 — with t = 2^(log x): pt² − qt + s ≤ 0, so t runs between the two roots and a/b = 10^(log₂ of their ratio).

``check`` halves intervals in log x."""
from math import log2, sqrt

PARAMS = {'p': 4, 'q': 9, 's': 2}
ANSWER = 1000
VARIANTS = [{'p': 2, 'q': 5}, {'p': 1, 'q': 3}]


def solve(p=4, q=9, s=2):
    d = sqrt(q * q - 4 * p * s)
    return 10 ** log2((q + d) / (q - d))


def check(p=4, q=9, s=2):
    def f(u):                           # u = log x
        return p * 2 ** (2 * u) - q * 2 ** ((u - 1) + 1) + s
    mid = log2(q / (2 * p))
    ends = []
    for far in (mid - 20, mid + 20):
        lo, hi = mid, far
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) <= 0 else (lo, m)
        ends.append(lo)
    return 10 ** (ends[1] - ends[0])
