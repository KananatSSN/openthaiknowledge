"""ข้อ 27 — log₂5 = 3pq, so log 5 = 3pq/(1 + 3pq); evaluated with the true p and q it is log₁₀ 5.

``check`` takes the logarithm and rejects the other three expressions."""
from math import log, log10

PARAMS = {'y': 5}
ANSWER = 0.6989700043360189
VARIANTS = [{'y': 6}]


def solve(y=5):
    # log y to base 2y; for y = 5 this is the common logarithm
    p, q = log(3) / log(8), log(y) / log(3)
    return 3 * p * q / (1 + 3 * p * q)


def check(y=5):
    value = log10(y) / log10(2 * y)
    p, q = log(3, 8), log(y, 3)
    assert min(abs(value - w) for w in (p * q, (3 * p + q) / 5, (1 + 3 * p * q) / (p + q))) > 1e-3
    return value
