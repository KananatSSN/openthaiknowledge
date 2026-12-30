"""ข้อ 8 — 1,000 and then 900. The answer is the option number.

``check`` counts the larger ones; o lists the values, the missing one put in."""
PARAMS = {'o': [700, 800, 1000, 900, 800]}
ANSWER = 4
VARIANTS = [{'o': [800, 1000, 900, 800, 700]}]


def solve(o=[700, 800, 1000, 900, 800]):
    assert 700 + 300 in o
    return o.index(sorted(o)[-2]) + 1


def check(o=[700, 800, 1000, 900, 800]):
    return next(k for k, x in enumerate(o, 1) if sum(y > x for y in o) == 1)

