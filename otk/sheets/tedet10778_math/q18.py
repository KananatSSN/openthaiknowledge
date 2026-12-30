"""ข้อ 18 — 64/63 = 1.015873015873….

``check`` divides digit by digit; n is the place 88."""
PARAMS = {'n': 88}
ANSWER = 8
VARIANTS = [{'n': 90}]


def solve(n=88):
    return int('015873'[(n - 1) % 6])


def check(n=88):
    return 64 * 10 ** n // 63 % 10

