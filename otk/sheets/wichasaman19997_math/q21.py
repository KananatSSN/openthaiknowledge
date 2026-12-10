"""ข้อ 21 — f(1) = 6 and f′(x) = 3x² + 2, so g′(6) = 1/f′(1) = 1/5.

The answer is (f⁻¹)′(y) for f(x) = x³ + px + q (p > 0, so f is increasing). ``solve`` finds f⁻¹(y) by
bisection and uses 1/f′; ``check`` differentiates the inverse numerically."""

PARAMS = {'p': 2, 'q': 3, 'y': 6}
ANSWER = 0.2
TOL = 1e-6
VARIANTS = [{'y': 15}, {'y': 3}, {'p': 1, 'q': 1, 'y': 11}]


def _inverse(p, q, y):
    lo, hi = -1e3, 1e3
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid ** 3 + p * mid + q < y else (lo, mid)
    return lo


def solve(p=2, q=3, y=6):
    x = _inverse(p, q, y)
    return 1 / (3 * x * x + p)


def check(p=2, q=3, y=6):
    h = 1e-5
    return (_inverse(p, q, y + h) - _inverse(p, q, y - h)) / (2 * h)
