"""ข้อ 17 — √x ≈ √9 + (x − 9)/(2√9): √8.8 ≈ 3 − 0.2/6 = 2.9667, to three decimals 2.967.

The answer is the linear estimate of √n from the square a, rounded to three decimals. ``check`` uses a numeric derivative."""

PARAMS = {'n': 8.8, 'a': 9}
ANSWER = 2.967
VARIANTS = [{'n': 9.3}, {'n': 15.5, 'a': 16}, {'n': 26.0, 'a': 25}]
TOL = 1e-9


def solve(n=8.8, a=9):
    import math
    r = math.isqrt(a)
    return round(r + (n - a) / (2 * r), 3)


def check(n=8.8, a=9):
    import math
    from otk.sheets.buu73217_math._num import deriv
    return round(math.sqrt(a) + deriv(math.sqrt, float(a)) * (n - a), 3)
