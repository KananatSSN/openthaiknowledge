"""ข้อ 3 — 11.11 − 1.1 = 10.01.

``check`` counts hundredths; n is the 11 above the 100."""
PARAMS = {'n': 11}
ANSWER = 10.01
TOL = 1e-09
VARIANTS = [{'n': 37}]


def solve(n=11):
    return round(11 + n / 100 - 1.1, 2)


def check(n=11):
    return (1100 + n - 110) / 100

