"""ข้อ 9 — Two of the sticks can point opposite ways, never all three. The answer is the option number.

``check`` puts the free ends on a line; o lists the lengths."""
from itertools import combinations, product

PARAMS = {'o': (1, 3, 4, 9, 13)}
ANSWER = 5
VARIANTS = [{'o': (1, 3, 5, 9, 10)}]


def solve(o=(1, 3, 4, 9, 13)):
    ways = {1, 3, 9, 1 + 3, 1 + 9, 3 + 9}
    return [v in ways for v in o].index(False) + 1


def check(o=(1, 3, 4, 9, 13)):
    ends = [s for a, b, c in product((-1, 1), repeat=3) for s in combinations((0, a, 3 * b, 9 * c), 2)]
    can = {abs(x - y) for x, y in ends if x * y <= 0}
    bad = [k for k, v in enumerate(o, 1) if v not in can]
    return bad[0] if len(bad) == 1 else None

