"""ข้อ 21 — Each pair 2k − 1, 2k gives −1. The answer is the option number.

``check`` adds both rows; o lists the options."""
PARAMS = {'o': (50, 25, 0, -25, -50)}
ANSWER = 5
VARIANTS = [{'o': (-50, 25, 0, -25, 50)}]


def solve(o=(50, 25, 0, -25, -50)):
    return o.index(-100 // 2) + 1


def check(o=(50, 25, 0, -25, -50)):
    m, n = sum(range(1, 101, 2)), sum(range(2, 101, 2))
    return next(k for k, v in enumerate(o, 1) if v + n == m)

