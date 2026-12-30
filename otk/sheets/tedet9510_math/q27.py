"""ข้อ 27 — E is fourth, so D fifth and C first. The answer is the option number.

``check`` tries all orders; o lists the horses, g the guesses."""
from itertools import permutations

PARAMS = {'o': 'ABCDE', 'g': (('B', 3), ('C', 5), ('E', 4), ('D', 5), ('A', 1), ('D', 4), ('C', 1), ('B', 2), ('A', 3), ('D', 4))}
ANSWER = 3
VARIANTS = [{'o': 'BCDEA', 'g': (('B', 3), ('C', 5), ('E', 4), ('D', 5), ('A', 1), ('D', 4), ('C', 1), ('B', 2), ('A', 3), ('D', 4))}]


def solve(o='ABCDE', g=(('B', 3), ('C', 5), ('E', 4), ('D', 5), ('A', 1), ('D', 4), ('C', 1), ('B', 2), ('A', 3), ('D', 4))):
    good = [w for w in permutations('ABCDE') if all(any(w[n - 1] == h for h, n in g if h == x) for x in 'ABCDE')]
    assert len(good) == 1
    return o.index(good[0][0]) + 1


def check(o='ABCDE', g=(('B', 3), ('C', 5), ('E', 4), ('D', 5), ('A', 1), ('D', 4), ('C', 1), ('B', 2), ('A', 3), ('D', 4))):
    left = {x: {n for h, n in g if h == x} for x in 'ABCDE'}
    fixed = {}
    while left:
        x = min(left, key=lambda k: len(left[k]))
        if len(left[x]) > 1:
            return None
        fixed[x] = left.pop(x).pop()
        left = {k: v - {fixed[x]} for k, v in left.items()}
    return next(k for k, x in enumerate(o, 1) if fixed[x] == 1)

