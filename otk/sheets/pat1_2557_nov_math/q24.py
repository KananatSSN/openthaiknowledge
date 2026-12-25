"""ข้อ 24 — L is the least-squares line. x̄ = 3, so b = ȳ = (56 + b)/5, b = 14, not 13. The slope is 26/10 = 2.6, and half of it is
1.3: only ข.

``ys`` are the four known values and ``claims`` the 13 and 1.3. ``check`` finds b by bisection, fitting the line each
time."""
from fractions import Fraction

PARAMS = {'ys': (9, 11, 17, 19), 'claims': (13, Fraction(13, 10))}
ANSWER = 'ข'
VARIANTS = [{'claims': (14, Fraction(13, 10))}, {'ys': (5, 7, 13, 15)}, {'ys': (8, 10, 16, 18), 'claims': (13, 1)}]


def solve(ys, claims):
    b = Fraction(sum(ys), 4)
    slope = Fraction(-2 * ys[0] - ys[1] + ys[2] + 2 * ys[3], 10)
    return ('ก' if b == claims[0] else '') + ('ข' if slope / 2 == claims[1] else '') or 'ไม่มี'


def check(ys, claims):
    def fit(b):
        pts = list(zip((1, 2, 3, 4, 5), (ys[0], ys[1], b, ys[2], ys[3])))
        sx, sy = sum(x for x, _ in pts), sum(y for _, y in pts)
        slope = (5 * sum(x * y for x, y in pts) - sx * sy) / (5 * sum(x * x for x, _ in pts) - sx * sx)
        return slope, (sy - slope * sx) / 5
    lo, hi = -100.0, 100.0
    for _ in range(100):
        b = (lo + hi) / 2
        slope, start = fit(b)
        lo, hi = (b, hi) if slope * 3 + start > b else (lo, b)
    return ('ก' if abs(lo - claims[0]) < 1e-6 else '') + ('ข' if abs(slope / 2 - claims[1]) < 1e-6 else '') or 'ไม่มี'
