"""ข้อ 1 — P(P(A)) has 16 members and P(A) has 4; they share ∅ and {∅}, so the union has 18.

A holds ∅ (or not) and ``others`` numbers. ``check`` builds the sets."""
from itertools import combinations

PARAMS = {'others': 1, 'empty': True}
ANSWER = 18
VARIANTS = [{'others': 0}, {'others': 2}, {'others': 2, 'empty': False}]


def solve(others=1, empty=True):
    n = 2 ** (others + empty)
    return 2 ** n + n - (2 if empty else 1)


def check(others=1, empty=True):
    def power(s):
        s = list(s)
        return {frozenset(c) for r in range(len(s) + 1) for c in combinations(s, r)}
    A = set(range(1, others + 1)) | ({frozenset()} if empty else set())
    return len(power(power(A)) | power(A))
