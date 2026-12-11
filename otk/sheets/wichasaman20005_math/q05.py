"""ข้อ 5 — log₉ 3 + log₃ 9 = 1/2 + 2 = 5/2, so x = 4^(5/2) = 32.

log_b x = log_p q + log_q p. ``check`` bisects log_b x − (right side) in x."""
import math

PARAMS = {'b': 4, 'p': 9, 'q': 3}
ANSWER = 32
TOL = 1e-9
VARIANTS = [{'b': 8, 'p': 8, 'q': 2}, {'b': 2, 'p': 27, 'q': 3}, {'b': 4, 'p': 16, 'q': 4}]


def solve(b=4, p=9, q=3):
    e = math.log(q) / math.log(p) + math.log(p) / math.log(q)
    return b ** e


def check(b=4, p=9, q=3):
    rhs = math.log10(q) / math.log10(p) + math.log10(p) / math.log10(q)
    f = lambda x: math.log10(x) / math.log10(b) - rhs
    lo, hi = 1.0, 2.0
    while f(hi) < 0:
        hi *= 2
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return (lo + hi) / 2
