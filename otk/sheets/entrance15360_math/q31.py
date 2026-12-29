"""ข้อ 31 — P = 0.3 + 0.3 − 0.09.

``check`` counts the numbers 00 to 99."""
PARAMS = {'tens': 7, 'units': 2}
ANSWER = 0.51
VARIANTS = [{'tens': 5}, {'units': 4}]


def solve(tens=7, units=2):
    a, b = (10 - tens) / 10, (units + 1) / 10
    return a + b - a * b


def check(tens=7, units=2):
    return sum(k // 10 >= tens or k % 10 <= units for k in range(100)) / 100
