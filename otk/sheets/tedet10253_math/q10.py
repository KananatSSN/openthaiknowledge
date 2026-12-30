"""ข้อ 10 — 1,160 − 260 − 520 − 230. The answer is the option number.

``check`` adds up pictures; o lists large and small pictures."""
PARAMS = {'o': [(1, 5), (1, 6), (1, 7), (2, 4), (2, 5)]}
ANSWER = 1
VARIANTS = [{'o': [(1, 6), (1, 7), (2, 4), (2, 5), (1, 5)]}]


def solve(o=[(1, 5), (1, 6), (1, 7), (2, 4), (2, 5)]):
    return o.index(divmod((1160 - 3 * 260 - 230) // 10, 10)) + 1


def check(o=[(1, 5), (1, 6), (1, 7), (2, 4), (2, 5)]):
    return next(k for k, (a, b) in enumerate(o, 1) if 100 * (2 + 4 + 2 + a) + 10 * (6 + 12 + 3 + b) == 1160)

