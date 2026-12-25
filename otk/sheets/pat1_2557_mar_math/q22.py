"""ข้อ 22 — with t = −2 … 2 the slope is 13/10 = 1.3 whatever a is; at t = 5 the line gives ȳ + 6.5 = 10.28, ȳ = 3.78 and
a = 18.9 − 15.5 = 3.4: 340,000 people.

``ys`` are the other four values in units of 10,000 people. The answer is in people. ``check`` finds a by bisection on the
least-squares line."""
from fractions import Fraction

PARAMS = {'ys': (12, 26, 54, 63), 'predict': 1028000}
ANSWER = 340000
TOL = 1e-3
VARIANTS = [{'predict': 1000000}, {'ys': (10, 20, 40, 50), 'predict': 800000}, {'ys': (12, 24, 50, 60)}]


def solve(ys, predict):
    slope = Fraction(2 * (ys[3] - ys[0]) + ys[2] - ys[1], 10)
    mean = Fraction(predict, 10000) - 5 * slope
    return (5 * mean - sum(ys)) * 10000


def check(ys, predict):
    def guess(a):
        t = [2550, 2551, 2552, 2553, 2554]
        y = [ys[0], ys[1], a, ys[2], ys[3]]
        n, st, sy = 5, sum(t), sum(y)
        b = (n * sum(u * v for u, v in zip(t, y)) - st * sy) / Fraction(n * sum(u * u for u in t) - st * st)
        return (sy - b * st) / n + b * 2557
    lo, hi = Fraction(-1000), Fraction(1000)
    for _ in range(60):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if guess(a) * 10000 < predict else (lo, a)
    return float(lo * 10000)
