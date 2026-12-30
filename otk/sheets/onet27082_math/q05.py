"""ข้อ 5 — 100 − 82.5 = 17.5 % of 3000 are 525.

``check`` counts the pupils of the other kinds; n is the 3000."""
PARAMS = {'n': 3000}
ANSWER = 525
VARIANTS = [{'n': 2000}]


def solve(n=3000):
    return round(n * (100 - 48.6 - 22.4 - 10.6 - 0.9) / 100)


def check(n=3000):
    return n - sum(n * k // 1000 for k in (486, 224, 106, 9))

