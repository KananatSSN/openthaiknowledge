"""ข้อ 21 — (1 − p)⁵ = (1/2)¹⁰, so 1 − p = 1/4 and p = 3/4.

``check`` adds the binomial terms and bisects; e is the exponent of 1/2."""
from math import comb

PARAMS = {'e': 10}
ANSWER = 3 / 4
VARIANTS = [{'e': 5}]


def solve(e=10):
    return 1 - 2 ** (-e / 5)


def check(e=10):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        p = (lo + hi) / 2
        some = sum(comb(5, k) * p ** k * (1 - p) ** (5 - k) for k in range(1, 6))
        lo, hi = (p, hi) if some < 1 - 0.5 ** e else (lo, p)
    return lo
