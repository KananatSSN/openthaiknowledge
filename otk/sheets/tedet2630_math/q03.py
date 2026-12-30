"""ข้อ 3 — Six quadrilaterals. The answer is the option number.

``check`` lets the kinds compete; o lists how many there are of each kind."""
PARAMS = {'o': (3, 2, 4, 6, 0)}
ANSWER = 4
VARIANTS = [{'o': (3, 2, 7, 6, 0)}]


def solve(o=(3, 2, 4, 6, 0)):
    return o.index(max(o)) + 1


def check(o=(3, 2, 4, 6, 0)):
    return next(k for k, v in enumerate(o, 1) if sum(w >= v for w in o) == 1)

