"""ข้อ 12 — A × B takes the first member from A and the second from B: (2, b).

The answer lists the pairs that belong to A × B by option number. ``check`` lists the product."""
from itertools import product

PAIRS = ((2, 'b'), ('b', 'a'), ('a', 1), (1, 2))
PARAMS = {'left': (1, 2), 'right': ('a', 'b')}
ANSWER = '1'
VARIANTS = [{'left': ('a', 'b'), 'right': (1, 2)}, {'right': (1, 2, 'b')}]


def solve(left=(1, 2), right=('a', 'b')):
    return ', '.join(str(i) for i, (x, y) in enumerate(PAIRS, 1) if x in left and y in right)


def check(left=(1, 2), right=('a', 'b')):
    every = set(product(left, right))
    return ', '.join(str(i) for i, p in enumerate(PAIRS, 1) if p in every)
