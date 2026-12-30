"""ข้อ 18 — 9 + 7 = 16.

``check`` computes the whole number; n is the power 134."""
PARAMS = {'n': 134}
ANSWER = 6
VARIANTS = [{'n': 135}]


def solve(n=134):
    last = (1, 3, 9, 7)
    return (last[n % 4] + last[75 % 4]) % 10


def check(n=134):
    return (3 ** n + 3 ** 75) % 10

