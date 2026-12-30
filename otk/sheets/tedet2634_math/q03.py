"""ข้อ 3 — 400, 401, 396, 399 and 400. The answer is the option number.

``check`` lets the numbers compete; o holds the start and the change."""
PARAMS = {'o': ((0, 400), (390, 11), (399, -3), (401, -2), (380, 20))}
ANSWER = 2
VARIANTS = [{'o': ((0, 400), (390, 9), (399, -3), (401, -2), (380, 25))}]


def solve(o=((0, 400), (390, 11), (399, -3), (401, -2), (380, 20))):
    v = [a + b for a, b in o]
    return v.index(max(v)) + 1


def check(o=((0, 400), (390, 11), (399, -3), (401, -2), (380, 20))):
    return next(k for k, (a, b) in enumerate(o, 1) if all(a - c >= d - b for c, d in o))

