"""ข้อ 20 — 2ˣ = 3, and the logarithms chain to y = log 4: log₂ 3 · 2 log 2.

``check`` finds x by halving."""
from fractions import Fraction as F
from math import log, log2, log10

PARAMS = {'s': F(10, 3)}
ANSWER = 0.9542425094393249
VARIANTS = [{'s': F(5, 2)}, {'s': F(17, 4)}]


def solve(s=F(10, 3)):
    t = next(t for t in (2, 3, 4) if t + F(1, t) == s)
    return log2(t) * log10(4)


def check(s=F(10, 3)):
    lo, hi = 0.0, 20.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 2 ** x + 2 ** -x < s else (lo, x)
    return lo * log(4, 6) * log(6, 8) * log(8, 10)
