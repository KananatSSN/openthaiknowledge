"""ข้อ 7 — (3x − x⁴)/(x⁵ − x⁴ − 3x + 1): divide by x⁵; the numerator's degree 4 is below 5, so the limit at ∞ is 0.

The answer is the limit at ∞ of (3x − xⁿ)/(x⁵ − x⁴ − 3x + 1): 0, −1 or "-inf". ``check`` evaluates at large x."""

PARAMS = {'n': 4}
ANSWER = 0
VARIANTS = [{'n': 5}, {'n': 6}, {'n': 2}]


def solve(n=4):
    return 0 if n < 5 else (-1 if n == 5 else "-inf")


def check(n=4):
    vals = [(3 * x - x ** n) / (x ** 5 - x ** 4 - 3 * x + 1) for x in (1e4, 1e6)]
    if abs(vals[1]) > 10 * abs(vals[0]) and abs(vals[1]) > 1e3:
        return "-inf" if vals[1] < 0 else "inf"
    v = vals[1]
    return int(round(v)) if abs(v - round(v)) < 1e-3 else v
