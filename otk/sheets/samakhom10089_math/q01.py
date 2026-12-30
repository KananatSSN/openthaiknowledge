"""ข้อ 1 — {∅, {∅}} ⊂ A, so {{∅, {∅}}} belongs to P(P(A)); X ∩ Y = ∅ and P(P(∅)) has 2 members: only statement 1.

``check`` builds the sets as frozensets; ``extra`` puts ∅ into X as well."""
from itertools import combinations

PARAMS = {'extra': False}
ANSWER = '1'
VARIANTS = [{'extra': True}]


def solve(extra=False):
    # with ∅ in both sets, X ∩ Y = {∅} and P(P(X ∩ Y)) has 2² = 4 members; ∅ belongs to every power set
    size = 2 ** 2 ** (1 if extra else 0)
    return ', '.join(['1'] + (['2'] if size == 16 else [])) + (f' ({size})' if extra else '')


def check(extra=False):
    def power(s):
        return frozenset(frozenset(c) for k in range(len(s) + 1) for c in combinations(s, k))
    e = frozenset()
    one = frozenset({e})
    pair = frozenset({e, one})
    A, Y = frozenset({e, one, frozenset({one}), pair}), pair
    X = frozenset({frozenset({pair})} | ({e} if extra else set()))
    first, size = X <= power(power(A)), len(power(power(X & Y)))
    return ', '.join(k for k, ok in (('1', first), ('2', size == 16)) if ok) + (f' ({size})' if extra else '')
