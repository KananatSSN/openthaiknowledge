"""ข้อ 5 — 45 + 16 + 5 = 66.

``check`` counts in satang; n is the number of 50-satang coins."""
PARAMS = {'n': 32}
ANSWER = 66
VARIANTS = [{'n': 40}]


def solve(n=32):
    return 45 + n / 2 + 5


def check(n=32):
    return sum([100] * 45 + [50] * n + [25] * 20) / 100

