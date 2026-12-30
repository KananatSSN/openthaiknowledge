"""ข้อ 31 — The graphs meet at 0 < a < 1, where 4ᵃ > 1: Σaⁿ converges, Σ(4ᵃ)ⁿ does not, and the other two are wrong.

``check`` finds a by bisection and tests the options; b is the base 4."""
from math import log

PARAMS = {'b': 4}
ANSWER = '1'
VARIANTS = [{'b': 1 / 4}]


def solve(b=4):
    # b = 1/4: 0 < bᵃ < 1 as well, so option 2 also holds
    return '1' if b > 1 else '1, 2'


def check(b=4):
    lo, hi = 1e-9, 1.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if b ** a < log(a) / log(1 / 2) else (lo, a)
    ratio = log(lo) / log(1 / 2)
    assert abs(b ** lo - ratio) < 1e-9
    good = (abs(lo) < 1, abs(ratio) < 1, abs(lo) >= 1, lo <= 0)
    return ', '.join(k for k, ok in zip('1234', good) if ok)
