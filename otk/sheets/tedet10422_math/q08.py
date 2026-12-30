"""ข้อ 8 — 148 lies between 146 and 208. The answer is the option number.

``check`` puts the years in order; o is in millions of years, 0 for none of them."""
PARAMS = {'o': [72, 210, 148, 240, 0]}
ANSWER = 3
VARIANTS = [{'o': [148, 72, 210, 240, 0]}]


def solve(o=[72, 210, 148, 240, 0]):
    good = [k for k, x in enumerate(o, 1) if 146 < x < 208]
    return good[0] if good else o.index(0) + 1


def check(o=[72, 210, 148, 240, 0]):
    return next(k for k, x in enumerate(o, 1) if sorted([x, 65, 146, 208, 230, 270]).index(x) == 2)

