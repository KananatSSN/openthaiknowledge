"""ข้อ 3 — 30 and 18.

``check`` sorts the numbers of pupils; b lists the bars in units of 3 pupils."""
PARAMS = {'b': (6, 3, 10, 5)}
ANSWER = 12
VARIANTS = [{'b': (6, 3, 11, 5)}]


def solve(b=(6, 3, 10, 5)):
    first, second = sorted(b)[:-3:-1]
    return 3 * (first - second)


def check(b=(6, 3, 10, 5)):
    pupils = [15 * x // 5 for x in b]
    top = max(pupils)
    return top - max(x for x in pupils if x < top)

