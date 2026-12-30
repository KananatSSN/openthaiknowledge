"""ข้อ 27 — 1,352,586,474.

``check`` subtracts instead of multiplying; n is the first factor."""
PARAMS = {'n': 13526}
ANSWER = 13
VARIANTS = [{'n': 23526}]


def solve(n=13526):
    x = n * 99999
    return x // 10 ** 4 % 10 + x // 10 ** 5 % 10


def check(n=13526):
    text = str(n * 100000 - n)
    return int(text[-5]) + int(text[-6])

