"""ข้อ 95 — A ∪ B = C says exactly that A and B lie in C and that C − B lies in A; the others fail: option 3.

``check`` goes through all subsets of a 3-element set; sign is the relation printed in option 4."""
from itertools import product

PARAMS = {'sign': '≠'}
ANSWER = '3'
VARIANTS = [{'sign': '='}]


def solve(sign='≠'):
    # (B ∪ A) ∩ A = A always
    return '3, 4' if sign == '=' else '3'


def check(sign='≠'):
    good = set('1234')
    for A, B, C in product(range(8), repeat=3):
        def inside(X, Y):
            return X & ~Y == 0
        absorbed = (B | A) & (0 | A) == A
        rules = {'1': C & ~(A | B) == (C & ~A) | (C & ~B), '2': A & B != A & C or B == C,
                 '3': (inside(A, C) and inside(B, C) and inside(C & ~B, A)) == (A | B == C),
                 '4': absorbed if sign == '=' else not absorbed}
        good = {k for k in good if rules[k]}
    return ', '.join(sorted(good))
