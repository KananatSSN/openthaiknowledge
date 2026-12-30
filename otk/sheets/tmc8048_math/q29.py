"""ข้อ 29 — With M as the origin the centre is (0, 2√2 − r) and √(16 + (2√2 − r)²) = 4 + r, so r = 2 − √2 and a + b = 4.

``check`` finds r by bisection and the primes by search; L is BC, and the answer is found from 8r/L."""
from math import hypot, sqrt

PARAMS = {'L': 8}
ANSWER = 4
VARIANTS = [{'L': 16}]


def solve(L=8):
    # r = (L/8)(2 − √2)
    k = L // 8
    return 2 * k + 2 * k * k


def check(L=8):
    m = L / 2
    top = m / sqrt(2)                                      # height of P above BC
    lo, hi = 0.0, top
    for _ in range(200):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if hypot(m, top - r) > m + r else (lo, r)
    found = [a + b for a in range(1, 12) for b in range(1, 100) if a > lo and abs((a - lo) ** 2 - b) < 1e-9]
    assert len(found) == 1
    return found[0]
