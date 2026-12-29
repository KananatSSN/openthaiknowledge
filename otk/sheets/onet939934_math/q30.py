"""ข้อ 30 — ȳ = 2·4 + 1 = 9, so a = 15 and the variance of 5, 7, 9, 15 is (16 + 4 + 0 + 36)/4 = 14.

``check`` works with x and multiplies its variance by 4."""
PARAMS = {'xbar': 4}
ANSWER = 14
VARIANTS = [{'xbar': 3}]


def solve(xbar=4):
    m = 2 * xbar + 1
    y = [5, 7, 9, 4 * m - 21]
    return sum((v - m) ** 2 for v in y) / 4


def check(xbar=4):
    x = [2, 3, 4, 4 * xbar - 9]
    return 4 * (sum(v * v for v in x) / 4 - xbar ** 2)
