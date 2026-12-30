"""ข้อ 7 — 316 + 80.

``check`` checks the rule with the two complete parts; a is the 316."""
PARAMS = {'a': 316}
ANSWER = 396
VARIANTS = [{'a': 257}]


def solve(a=316):
    return a + 80


def check(a=316):
    step = {91 - 11, 103 - 23}
    return next(v for v in range(1000) if step == {v - a})

