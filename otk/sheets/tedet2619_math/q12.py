"""ข้อ 12 — 16 children are left for the two fruits.

``check`` tries the numbers; t is the 50 children."""
PARAMS = {'t': 50}
ANSWER = 12
VARIANTS = [{'t': 60}]


def solve(t=50):
    rest = t - 2 * (8 + 4 + 5)
    return (rest + 8) // 2


def check(t=50):
    return next(o for o in range(8, t) if o + (o - 8) + 16 + 8 + 10 == t)

