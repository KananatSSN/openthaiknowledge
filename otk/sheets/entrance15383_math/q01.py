"""ข้อ 1 — of the 25 pairs only (1, 2) is a member of A; (3, 2) is not a pair of A × A.

``check`` builds the sets."""
from itertools import product

PARAMS = {'second': (3, 2)}
ANSWER = 24
VARIANTS = [{'second': (0, 2)}, {'second': (2, 1)}]


def solve(second=(3, 2)):
    return 25 - 1 - all(v in (0, 1, 2) for v in second)


def check(second=(3, 2)):
    A = {0, 1, 2, (1, 2), second}
    return len(set(product(A, A)) - A)
