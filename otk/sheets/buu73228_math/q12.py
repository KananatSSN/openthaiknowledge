"""ข้อ 5 — f = (4 − √(x² − 2x + 16))/(x − 2) (x ≠ 2), −1/x² at 2: rationalising gives −x/(4 + √(x² − 2x + 16)) → −2/8 = −1/4 = f(2),
so f is continuous at 2.

The answer is (continuous?, limit at 2) for (k − √(x² − 2x + k²))/(x − 2). ``check`` evaluates near 2."""

PARAMS = {'k': 4.0}
ANSWER = (True, -0.25)
VARIANTS = [{'k': 2.0}, {'k': 8.0}, {'k': 1.0}]
TOL = 1e-6


def solve(k=4.0):
    lim = -2 / (2 * k)
    return (abs(lim - (-1 / 4)) < 1e-12, lim)


def check(k=4.0):
    from otk.sheets.buu73217_math._num import near
    lim = near(lambda x: (k - (x * x - 2 * x + k * k) ** 0.5) / (x - 2), 2.0)
    return (abs(lim - (-1 / 2 ** 2)) < 1e-6, lim)
