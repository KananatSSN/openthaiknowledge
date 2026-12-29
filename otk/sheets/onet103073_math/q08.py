"""ข้อ 8 — The odd numbers of U whose square is not below 9: {3, 5, 7, 9}.

The answer is the sorted tuple. ``check`` builds both sets."""

PARAMS = {'low': -2, 'high': 9, 'bound': 9}
ANSWER = (3, 5, 7, 9)
VARIANTS = [{'low': -6}, {'bound': 30}, {'high': 14, 'bound': 2}]


def solve(low=-2, high=9, bound=9):
    return tuple(x for x in range(low, high + 1) if x % 2 and x * x >= bound)


def check(low=-2, high=9, bound=9):
    U = set(range(low, high + 1))
    A = {x for x in U if (x + 1) % 2 == 0}
    B = {x for x in U if x ** 2 < bound}
    return tuple(sorted(A - B))
