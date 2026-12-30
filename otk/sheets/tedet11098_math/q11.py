"""ข้อ 11 — The digits are 4, 1 and 5.

``check`` computes the numbers; n is the exponent 50."""
PARAMS = {'n': 50}
ANSWER = 0
VARIANTS = [{'n': 51}]


def solve(n=50):
    return ({1: 2, 2: 4, 3: 8, 0: 6}[n % 4] + 1 + 5) % 10


def check(n=50):
    return (2 ** n + 3 ** 40 + 5 ** 30) % 10

