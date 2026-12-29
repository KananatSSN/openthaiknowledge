"""ข้อ 20 — log 2ᵏ = k log 2, so the sum is log 2 · Σk/2^(k + 1) = log 2.

``check`` adds terms."""
from math import log10

PARAMS = {'b': 2}                               # log b, log b², log b³, …
ANSWER = log10(2)
VARIANTS = [{'b': 3}]


def solve(b=2):
    return log10(b)


def check(b=2):
    return sum(log10(b ** k) / 2 ** (k + 1) for k in range(1, 200))
