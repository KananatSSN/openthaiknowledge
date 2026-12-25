"""ข้อ 24 — half of 11·5.2 lies below the mean m: 5m − 42.8 = 28.6, m = 14.28, and 11m − 42.8 = 114.28.

``md`` and ``low`` are the 5.2 and 42.8. ``check`` builds such data and finds m by bisection."""
from fractions import Fraction

PARAMS = {'md': Fraction(26, 5), 'low': Fraction(214, 5)}
ANSWER = Fraction(2857, 25)
VARIANTS = [{'md': 2}, {'low': 10}, {'md': Fraction(10, 11), 'low': 45}]


def solve(md, low):
    m = (low + 11 * md / 2) / 5
    return 11 * m - low


def check(md, low):
    each = float(low) / 5
    data = lambda m: [each] * 5 + [m] + [2 * m - each] * 5
    lo, hi = each, each + 1000
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if sum(abs(x - m) for x in data(m)) / 11 < md else (lo, m)
    return sum(data(lo)[5:])
