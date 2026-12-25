"""ข้อ 27 — A × A has 16 members and one of them, (1, 2), is in A: 15.

``pairs`` are the ordered pairs in A, next to 1, 2 and {1, 2}. ``check`` builds the sets."""
from itertools import product

PARAMS = {'pairs': ((1, 2),)}
ANSWER = 15
VARIANTS = [{'pairs': ((1, 3),)}, {'pairs': ((1, 2), (2, 1))}, {'pairs': ()}]


def solve(pairs):
    return (3 + len(pairs)) ** 2 - sum(a in (1, 2) and b in (1, 2) for a, b in pairs)


def check(pairs):
    A = {1, 2, frozenset((1, 2)), *pairs}
    return len(set(product(A, repeat=2)) - A)
