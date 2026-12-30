"""ข้อ 10 — 30 − 10 − 8 − 6 = 6. The answer is the option number.

``check`` tries the options in the total; o lists dark and light pictures, t is the 30."""
PARAMS = {'t': 30, 'o': ((0, 1), (0, 3), (1, 0), (1, 1), (1, 2))}
ANSWER = 4
VARIANTS = [{'t': 29, 'o': ((0, 1), (0, 3), (1, 0), (1, 1), (1, 2))}]


def solve(t=30, o=((0, 1), (0, 3), (1, 0), (1, 1), (1, 2))):
    return o.index(divmod(t - 10 - 8 - 6, 5)) + 1


def check(t=30, o=((0, 1), (0, 3), (1, 0), (1, 1), (1, 2))):
    return next(k for k, (a, b) in enumerate(o, 1) if 5 * (2 + 1 + 1 + a) + (3 + 1 + b) == t)

