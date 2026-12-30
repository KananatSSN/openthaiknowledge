"""ข้อ 8 — 41 − 3 − 6 − 2.

``check`` takes the whole change at once; a is the 41."""
PARAMS = {'a': 41}
ANSWER = 30
VARIANTS = [{'a': 52}]


def solve(a=41):
    v = a
    for d in (3, 6, 2):
        v -= d
    return v


def check(a=41):
    return next(v for v in range(a) if v + 3 + 6 + 2 == a)

