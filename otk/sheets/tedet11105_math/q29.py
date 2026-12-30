"""ข้อ 29 — Five empty squares are enough.

``check`` looks for the fewest empty squares; n is the size."""
from itertools import permutations

PARAMS = {'n': 5}
ANSWER = 20
VARIANTS = [{'n': 4}]


def solve(n=5):
    # every row needs an empty square; one permutation has to meet both diagonals
    assert any(any(p[k] == k for k in range(n)) and any(p[k] == n - 1 - k for k in range(n)) for p in permutations(range(n)))
    return n * n - n


def check(n=5):
    lines = [{(r, c) for c in range(n)} for r in range(n)] + [{(r, c) for r in range(n)} for c in range(n)]
    lines += [{(k, k) for k in range(n)}, {(k, n - 1 - k) for k in range(n)}]


    def reach(empty, left):
        full = next((x for x in lines if not x & empty), None)
        if full is None:
            return True
        return left > 0 and any(reach(empty | {c}, left - 1) for c in full)


    return n * n - next(k for k in range(n * n) if reach(frozenset(), k))

