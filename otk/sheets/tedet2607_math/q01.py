"""ข้อ 1 — x = 13 and y = −√25 = −5: the difference is 18.

``check`` searches the integers; m is the 13."""
PARAMS = {'m': 13}
ANSWER = 18
VARIANTS = [{'m': 11}]


def solve(m=13):
    return m + 5


def check(m=13):
    x = next(k for k in range(1, 100) if k * k == (-m) ** 2)
    y = next(k for k in range(0, -100, -1) if k ** 4 == 625)
    return x - y

