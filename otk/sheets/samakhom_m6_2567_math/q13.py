"""ข้อ 13 — two equal rows are not allowed, so at most one row is all 1 and each other has a 0: 9 − 2 = 7, and this is reached.

``n`` is the size 3. ``check`` works all matrices out."""
from itertools import product

PARAMS = {'n': 3}
ANSWER = 7
VARIANTS = [{'n': 1}, {'n': 2}, {'n': 4}]


def solve(n):
    return n * n - n + 1


def check(n):
    def det(M):
        if len(M) == 1:
            return M[0][0]
        return sum((-1) ** j * v * det([row[:j] + row[j + 1:] for row in M[1:]]) for j, v in enumerate(M[0]) if v)
    return max(sum(map(sum, M)) for M in product(product((0, 1), repeat=n), repeat=n) if det(M))
