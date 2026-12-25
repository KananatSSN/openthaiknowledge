"""ข้อ 35 — the line passes through the means (6000, 380,000) with slope 60 baht a piece, so 10,000 pieces give 620,000 baht.

The table holds symbols only. ``check`` builds scattered data with those means whose least squares line has the given
slope, fits it by the normal equations, and predicts."""
from fractions import Fraction

PARAMS = {'x_mean': 6000, 'y_mean': 380000, 'step': 1000, 'gain': 60000, 'ask': 10000}
ANSWER = 620000
VARIANTS = [{'ask': 7500}, {'gain': 45000}, {'x_mean': 5000, 'step': 500, 'ask': 3000}]


def solve(x_mean, y_mean, step, gain, ask):
    return y_mean + Fraction(gain, step) * (ask - x_mean)


def check(x_mean, y_mean, step, gain, ask):
    slope = Fraction(gain, step)
    # Twelve months off the line by +e, −2e, +e in turn over equal steps: the fitted line does not move.
    data = [(x_mean + d, y_mean + slope * d + e) for d, e in ((-900, 5000), (0, -10000), (900, 5000)) for _ in range(4)]
    n = len(data)
    sx, sy = sum(x for x, _ in data), sum(y for _, y in data)
    sxx, sxy = sum(x * x for x, _ in data), sum(x * y for x, y in data)
    b = Fraction(n * sxy - sx * sy, n * sxx - sx * sx)
    return (sy - b * sx) / n + b * ask
