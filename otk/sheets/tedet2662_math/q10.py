"""ข้อ 10 — 7,696 to 7,699.

``check`` tests all numbers; b is the 7,695."""
PARAMS = {'b': 7695}
ANSWER = 4
VARIANTS = [{'b': 7688}]


def solve(b=7695):
    return 7699 - b


def check(b=7695):
    return sum(str(v)[:2] == '76' for v in range(b + 1, 10000))

