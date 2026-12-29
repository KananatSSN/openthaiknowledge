"""ข้อ 32 — (x − 4)² = 13, so x² − 8x + 3 = (x − 4 + √13)(x − 4 − √13).

x² − 2hx + c; the answer is (h, number under the root). ``check`` finds the roots by bisection."""
import math

PARAMS = {'h': 4, 'c': 3}
ANSWER = (4, 13)
VARIANTS = [{'h': 5}, {'c': 6}, {'h': 3, 'c': -2}]


def solve(h=4, c=3):
    return (h, h * h - c)


def check(h=4, c=3):
    lo, hi = float(h), 100.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid * mid - 2 * h * mid + c < 0 else (lo, mid)
    other = c / lo
    assert math.isclose(lo + other, 2 * h, rel_tol=1e-9)
    return (h, (lo - h) ** 2)
