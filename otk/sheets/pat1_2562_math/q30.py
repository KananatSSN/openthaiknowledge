"""ข้อ 30 — salary is predicted from savings, so the line passes through the means (2, 64) and (1, 26) in thousands of baht:
slope 38, and savings of 1.5 give 45, that is 45,000 baht.

The table holds symbols only. All amounts are in baht. ``check`` builds scattered data with those means whose least
squares line meets the given prediction, fits it by the normal equations, and predicts."""
from fractions import Fraction

PARAMS = {'mean_pay': 64000, 'mean_save': 2000, 'save': 1000, 'pay': 26000, 'ask': 1500}
ANSWER = 45000
VARIANTS = [{'ask': 1800}, {'pay': 40000}, {'mean_save': 3000, 'save': 2000, 'ask': 3500}]


def solve(mean_pay, mean_save, save, pay, ask):
    slope = Fraction(mean_pay - pay, mean_save - save)
    return mean_pay + slope * (ask - mean_save)


def check(mean_pay, mean_save, save, pay, ask):
    slope = Fraction(mean_pay - pay, mean_save - save)
    # Off the line by +e, −2e, +e at equally spaced savings: such errors leave the fitted line unchanged.
    data = [(mean_save + d, mean_pay + slope * d + e) for d, e in ((-500, 700), (0, -1400), (500, 700))]
    n = len(data)
    sx, sy = sum(x for x, _ in data), sum(y for _, y in data)
    sxx, sxy = sum(x * x for x, _ in data), sum(x * y for x, y in data)
    b = Fraction(n * sxy - sx * sy, n * sxx - sx * sx)
    a = (sy - b * sx) / n
    assert a + b * save == pay
    return a + b * ask
