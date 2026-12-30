"""ข้อ 2 — 1,600 g. The answer is the option number.

``check`` looks outwards from the weight; o is in grams."""
PARAMS = {'o': [1800, 1500, 2000, 4000, 1900]}
ANSWER = 2
VARIANTS = [{'o': [1500, 2000, 4000, 1900, 1800]}]


def solve(o=[1800, 1500, 2000, 4000, 1900]):
    d = [abs(x - 4 * 400) for x in o]
    assert d.count(min(d)) == 1
    return d.index(min(d)) + 1


def check(o=[1800, 1500, 2000, 4000, 1900]):
    w, d = 400 + 400 + 400 + 400, 0
    while w - d not in o and w + d not in o:
        d += 10
    return next(k for k, x in enumerate(o, 1) if x in (w - d, w + d))

