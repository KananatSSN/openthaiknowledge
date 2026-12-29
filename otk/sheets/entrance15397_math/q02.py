"""ข้อ 2 — A has 3 and {1, 2, 3} outside B; the set {1, 2} is a member of B only.

``check`` builds the sets."""
PARAMS = {'inner': True}                        # {1, 2} is a member of B
ANSWER = '3'
VARIANTS = [{'inner': False}]


def solve(inner=True):
    return '3' if inner else '3, 4'


def check(inner=True):
    p, q = frozenset({1, 2}), frozenset({1, 2, 3})
    A, B = {1, 2, 3, q}, {1, 2, p} if inner else {1, 2}
    t = (A & B == {p}, A | B == {p, q}, A - B == {q, 3}, B - A == set())
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
