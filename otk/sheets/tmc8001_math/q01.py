"""ข้อ 1 — The set is a subset of itself and {T, M, C} is a subset, but neither is an element: two statements hold.

``check`` builds the sets; extra = True puts {T, M, C} into the big set as an element."""
PARAMS = {'extra': False}
ANSWER = 2
VARIANTS = [{'extra': True}]


def solve(extra=False):
    return 2 + extra


def check(extra=False):
    small = frozenset('TMC')
    big = frozenset(['I', 'T', 'M', 'C'] + ([small] if extra else []))
    return (big in big) + (big <= big) + (small in big) + (small <= big)
