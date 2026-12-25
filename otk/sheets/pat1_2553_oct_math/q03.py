"""ข้อ 3 — A = {−2, …, 2} and B leaves out only 0, so A − B = {0} and I − (A ∪ B) = ∅. Choice 3 forgets ∅; choice 4 is right.

``c`` and ``k`` are the 8 and −2. The answer lists the right choices. ``check`` builds the power sets."""
from itertools import combinations

PARAMS = {'c': 8, 'k': -2}
ANSWER = (4,)
VARIANTS = [{'k': -4}, {'c': 1, 'k': -4}, {'c': 1}]
WHOLE = range(-12, 13)


def solve(c, k):
    A = {x for x in WHOLE if 1 - c < x * x < 1 + c}
    B = {x for x in WHOLE if x * (3 * x + 1) >= -k}
    left, out = A - B, set(WHOLE) - A - B
    # ∅ is in P(A − B) but never in P(A) − P(A ∩ B)
    return tuple(i for i, r in enumerate((len(left) == 2, len(out) == 1, False, left == {0}), 1) if r)


def check(c, k):
    power = lambda s: {frozenset(t) for n in range(len(s) + 1) for t in combinations(sorted(s), n)}
    A = {x for x in WHOLE if abs(x * x - 1) < c}
    B = {x for x in WHOLE if 3 * x * x + x + k >= 0}
    out = {x for x in WHOLE if x not in A | B}
    P = power(A - B)
    right = (len(P) == 4, len(power(out)) == 2, P == power(A) - power(A & B), P - power(A & B) == {frozenset((0,))})
    return tuple(i for i, r in enumerate(right, 1) if r)
