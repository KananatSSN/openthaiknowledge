"""ข้อ 19 — 18 ÷ 2.

``check`` tries the weights; t lists the three pairs."""
PARAMS = {'t': (6, 5, 7)}
ANSWER = 9
VARIANTS = [{'t': (6, 7, 9)}]


def solve(t=(6, 5, 7)):
    return sum(t) // 2


def check(t=(6, 5, 7)):
    return next(a + b + c for a in range(20) for b in range(20) for c in range(20) if (a + b, b + c, a + c) == t)

