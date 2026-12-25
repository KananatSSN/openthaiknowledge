"""ข้อ 27 — the slope is (51.8 − 5·8)/12 = 0.98333…, so ŷ(2) = 8 − 3(0.98333…) = 5.05.

The table holds symbols only. ``check`` solves the normal equations from the four sums."""
from fractions import Fraction

PARAMS = {'n': 5, 'x_mean': 5, 'y_mean': 8, 'xy_mean': Fraction(259, 5), 'x_var': 12, 'ask': 2}
ANSWER = Fraction(101, 20)
VARIANTS = [{'ask': 7}, {'xy_mean': 46}, {'x_mean': 6, 'xy_mean': 57, 'x_var': 9}]


def solve(n, x_mean, y_mean, xy_mean, x_var, ask):
    return y_mean + (ask - x_mean) * Fraction(xy_mean - x_mean * y_mean) / x_var


def check(n, x_mean, y_mean, xy_mean, x_var, ask):
    sx, sy, sxy, sxx = n * x_mean, n * y_mean, n * xy_mean, n * (x_var + x_mean ** 2)
    det = n * sxx - sx * sx
    a, b = Fraction(sy * sxx - sx * sxy, det), Fraction(n * sxy - sx * sy, det)
    assert sy == n * a + b * sx and sxy == a * sx + b * sxx
    return a + b * ask
