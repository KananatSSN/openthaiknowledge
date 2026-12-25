"""ข้อ 25 — ก: 0.7·2 = 1.4 is right. ข: x from y needs its own line, with the slope 38/34 ≈ 1.1, not the first line turned round: wrong.

``gap`` and ``line`` are the claims of ก and of ข (slope, constant), to one decimal. The answer is (ก, ข). ``check`` solves the normal
equations."""
from fractions import Fraction

PARAMS = {'gap': 1.4, 'line': (1.4, -2.1)}
ANSWER = (True, False)
VARIANTS = [{'line': (1.1, -0.6)}, {'gap': 1.5}, {'gap': 1.5, 'line': (1.1, -0.6)}]


def solve(gap, line):
    b = (288 - 50 * 50 / 10) / (284 - 50 * 50 / 10)
    return abs(gap - 2 * 0.7) < 1e-9, (round(b, 1), round(5 - 5 * b, 1)) == line


def check(gap, line):
    def fit(n, sx, sy, sxx, sxy):
        d = n * sxx - sx * sx
        return Fraction(n * sxy - sx * sy, d), Fraction(sy * sxx - sx * sxy, d)
    b, _ = fit(10, 50, 50, 304, 288)
    c, d = fit(10, 50, 50, 284, 288)
    return abs(2 * round(float(b), 1) - gap) < 1e-9, abs(float(c) - line[0]) <= 0.05 and abs(float(d) - line[1]) <= 0.05
