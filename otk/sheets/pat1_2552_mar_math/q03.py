"""ข้อ 3 — ∅ is a member of A, so {∅} is a subset of A and choice 2 is wrong.

``members`` names the members ('0' for ∅, 'one' for {1}, 'pair' for {1, {1}}). The answer lists the wrong choices. ``check`` builds the
sets."""
PARAMS = {'members': ('0', '1', 'one')}
ANSWER = (2,)
VARIANTS = [{'members': ('1', 'one')}, {'members': ('0', 'one')}, {'members': ('0', '1', 'one', 'pair')}]


def solve(members):
    has = set(members)
    wrong = (False, '0' in has, not {'1', 'one'} <= has, {'one', 'pair'} <= has)
    return tuple(i for i, w in enumerate(wrong, 1) if w)


def check(members):
    F = frozenset
    one = F((1,))
    named = {'0': F(), '1': 1, 'one': one, 'pair': F((1, one))}
    A = {named[m] for m in members}
    right = (F() <= A, not {F()} <= A, {1, one} <= A, not {one, F((1, one))} <= A)
    return tuple(i for i, r in enumerate(right, 1) if not r)
