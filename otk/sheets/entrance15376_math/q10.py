"""ข้อ 10 — 2ⁿ = 64³ gives |A ∪ B| = 18, so |A − B| = 6 and |A| = 13.

``check`` builds the two sets and counts the pairs."""
from math import log2

PARAMS = {'both': 7, 'b': 12, 'subsets': 64 ** 3}
ANSWER = 78
VARIANTS = [{'both': 5}, {'subsets': 2 ** 15}]


def solve(both=7, b=12, subsets=64 ** 3):
    d = round(log2(subsets)) - b
    return (d + both) * d


def check(both=7, b=12, subsets=64 ** 3):
    n = 0
    while 2 ** n < subsets:
        n += 1
    B = set(range(b))
    A = set(range(b - both, n))
    assert len(A | B) == n and len(A & B) == both
    return sum(1 for _ in A for _ in A - B)
