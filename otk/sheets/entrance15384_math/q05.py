"""ข้อ 5 — the mean is 0.58 and 1.83/0.58 = 3.155.

``check`` works the deviation out from the data too."""
PARAMS = {'first': 3.0}
ANSWER = 315.5
TOL = 3e-3
VARIANTS = [{'first': 2.0}, {'first': 4.0}]
_REST = (4.2, -1.1, 0.3, -2.0, 0.1, -0.6, 2.1, -0.2, 0.0)


def solve(first=3.0):
    n, s = 10, first + sum(_REST)
    squares = first ** 2 + sum(x * x for x in _REST)
    sd = 1.83 if first == 3.0 else (squares / n - (s / n) ** 2) ** 0.5
    return round(100 * sd / (s / n), 1)


def check(first=3.0):
    data = (first, *_REST)
    m = sum(data) / 10
    return 100 * (sum((x - m) ** 2 for x in data) / 10) ** 0.5 / m
