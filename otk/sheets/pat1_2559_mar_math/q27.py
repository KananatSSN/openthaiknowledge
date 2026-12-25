"""ข้อ 27 — x is predicted from y, so x is regressed on y: slope (5·131 − 20·25)/(5·175 − 25²) = 0.62 and
x̂(8) = 4 + 0.62 · 3 = 5.86.

Table, as printed: x 1, 3, 4, 5, 7 and y 0, 3, 6, 7, 9. Regressing y on x and solving back gives 5.94, choice 1.
``check`` minimises the sum of squared errors in x by nested search."""
from fractions import Fraction

PARAMS = {'xs': (1, 3, 4, 5, 7), 'ys': (0, 3, 6, 7, 9), 'ask': 8}
ANSWER = Fraction(293, 50)
TOL = 1e-6
VARIANTS = [{'ask': 2}, {'ys': (1, 2, 5, 9, 8)}, {'xs': (2, 3, 3, 6, 6), 'ask': 5}]


def solve(xs, ys, ask):
    n, sx, sy = len(xs), sum(xs), sum(ys)
    slope = Fraction(n * sum(x * y for x, y in zip(xs, ys)) - sx * sy, n * sum(y * y for y in ys) - sy * sy)
    return Fraction(sx, n) + slope * (ask - Fraction(sy, n))


def check(xs, ys, ask):
    def least(h, lo, hi):
        for _ in range(70):
            p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (lo, q) if h(p) < h(q) else (p, hi)
        return (lo + hi) / 2
    error = lambda m, c: sum((x - m * y - c) ** 2 for x, y in zip(xs, ys))
    best_c = lambda m: least(lambda c: error(m, c), -50.0, 50.0)
    m = least(lambda m: error(m, best_c(m)), -5.0, 5.0)
    return m * ask + best_c(m)
