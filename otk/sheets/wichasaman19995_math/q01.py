"""ข้อ 1 — y = 6 − x meets y = x³ − 3x + c at x = 2, so f(2) = 4 and c = 2; x + 2 leaves f(−2) = 0.

The answer is the remainder of f(x) on division by x − r. ``check`` divides synthetically."""

PARAMS = {'k': 6, 'x0': 2, 'r': -2}
ANSWER = 0
VARIANTS = [{'k': 10}, {'x0': 3}, {'r': 1}, {'k': -4, 'x0': -1, 'r': 3}]


def solve(k=6, x0=2, r=-2):
    c = (k - x0) - (x0 ** 3 - 3 * x0)          # f(x0) is the line's height there
    return r ** 3 - 3 * r + c


def check(k=6, x0=2, r=-2):
    c = (k - x0) - (x0 ** 3 - 3 * x0)
    coeffs, acc = [1, 0, -3, c], 0
    for a in coeffs:                             # synthetic division by x − r
        acc = acc * r + a
    return acc
