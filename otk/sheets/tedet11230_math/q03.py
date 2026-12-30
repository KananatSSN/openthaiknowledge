"""ข้อ 3 — The hundred terms cancel in pairs. The answer is the option number.

``check`` adds the terms; o lists the options."""
PARAMS = {'o': (-2, -1, 0, 1, 2)}
ANSWER = 3
VARIANTS = [{'o': (0, -1, -2, 1, 2)}]


def solve(o=(-2, -1, 0, 1, 2)):
    return o.index(-(100 % 2)) + 1


def check(o=(-2, -1, 0, 1, 2)):
    total, term = 0, 1
    for _ in range(100):
        term = -term
        total += term
    return next(k for k, v in enumerate(o, 1) if v == total)

