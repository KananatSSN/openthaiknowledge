"""ข้อ 5 — 100 − 73.9 = 26.1 % of 2000 are 522.

``check`` counts the pupils of the other colours; n is the 2000."""
PARAMS = {'n': 2000}
ANSWER = 522
VARIANTS = [{'n': 3000}]


def solve(n=2000):
    return round(n * (100 - 40 - 22.4 - 10.6 - 0.9) / 100)


def check(n=2000):
    return n - sum(n * k // 1000 for k in (400, 224, 106, 9))

