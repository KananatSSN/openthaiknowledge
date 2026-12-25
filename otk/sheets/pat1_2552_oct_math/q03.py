"""ข้อ 3 — the one common member is the set {0, 1, 2}, so A ∩ P(A) = {{0, 1, 2}} and ก is wrong. ข: 3 < 15 is right.

``claim`` is the set in ก ('numbers' for {0, 1, 2}, 'set' for {{0, 1, 2}}) and ``sign`` the sign in ข. The answer is (ก, ข). ``check`` builds
the power set."""
from itertools import combinations

PARAMS = {'claim': 'numbers', 'sign': '<'}
ANSWER = (False, True)
VARIANTS = [{'claim': 'set'}, {'sign': '>'}, {'claim': 'set', 'sign': '>'}]


def solve(claim, sign):
    only_a, only_p = 4 - 1, 2 ** 4 - 1
    return claim == 'set', only_a < only_p if sign == '<' else only_a > only_p


def check(claim, sign):
    A = {0, 1, 2, frozenset((0, 1, 2))}
    P = {frozenset(c) for k in range(5) for c in combinations(A, k)}
    said = {0, 1, 2} if claim == 'numbers' else {frozenset((0, 1, 2))}
    m, n = len(A - P), len(P - A)
    return A & P == said, m < n if sign == '<' else m > n
