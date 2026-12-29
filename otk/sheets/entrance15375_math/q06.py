"""ข้อ 6 — the mean is 4, so a = 32 − 32 = 0 and the variance is 160/8 − 16 = 4 (dividing by n).

``check`` tries each a and takes the least sum of squares over a grid of M."""
DATA = (6, 5, 4, 3, 7, 3, 4)
PARAMS = {'data': DATA, 'm': 4}
ANSWER = 4
VARIANTS = [{'m': 5}, {'m': 4.5}]


def solve(data=DATA, m=4):
    n = len(data) + 1
    a = n * m - sum(data)
    return (sum(x * x for x in data) + a * a) / n - m * m


def check(data=DATA, m=4):
    for a in range(-20, 40):
        row = [*data, a]
        least, where = min((sum((x - g / 8) ** 2 for x in row), g / 8) for g in range(-40, 120))
        if where == m:
            return least / len(row)
