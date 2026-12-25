"""ข้อ 8 — Σyᵢ = Σxᵢ − (x₁ + x₁₀)/2, so Σxᵢ = 165 + 15 = 180; adding 1 + 2 + … + 10 = 55 gives a mean of 23.5.

``check`` builds ordered data with the given midrange and mean of the yᵢ, then averages."""
from fractions import Fraction

PARAMS = {'n': 10, 'mid': 15, 'y_mean': Fraction(55, 3)}
ANSWER = Fraction(47, 2)
VARIANTS = [{'y_mean': 15}, {'mid': 20, 'y_mean': 21}, {'n': 6, 'y_mean': 17}]


def solve(n, mid, y_mean):
    return ((n - 1) * y_mean + mid + Fraction(n * (n + 1), 2)) / n


def check(n, mid, y_mean):
    def data(middle):
        return [Fraction(mid - 40)] + [middle + i for i in range(n - 2)] + [Fraction(mid + 40)]

    def ys(xs):
        return sum((a + b) / 2 for a, b in zip(xs, xs[1:])) / (n - 1)
    y0, y1 = ys(data(Fraction(0))), ys(data(Fraction(1)))
    xs = data((y_mean - y0) / (y1 - y0))
    assert xs == sorted(xs) and ys(xs) == y_mean and (xs[0] + xs[-1]) / 2 == mid
    return sum(x + i for i, x in enumerate(xs, 1)) / n
