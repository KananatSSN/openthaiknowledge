"""ข้อ 13 — 7269, 7279, …, 7499.

``check`` tests all numbers between; b is the 7,505."""
PARAMS = {'b': 7505}
ANSWER = 24
VARIANTS = [{'b': 7600}]


def solve(b=7505):
    return (b - 1 - 7269) // 10 + 1


def check(b=7505):
    return sum(str(v)[-1] == '9' for v in range(7269, b))

