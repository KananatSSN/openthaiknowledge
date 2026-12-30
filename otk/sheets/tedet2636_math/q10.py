"""ข้อ 10 — The number from which both others are taken is the sum.

``check`` tries the three numbers; a and b are the addends."""
PARAMS = {'a': 26, 'b': 32}
ANSWER = 58
VARIANTS = [{'a': 26, 'b': 41}]


def solve(a=26, b=32):
    return a + b


def check(a=26, b=32):
    trio = (a, b, a + b)
    return next(s for s in trio if all(s - t in trio for t in trio if t != s))

