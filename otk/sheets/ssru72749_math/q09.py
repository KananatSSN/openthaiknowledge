"""ข้อ 9 — H ≤ G, |G| = 12, |H| = 4: He = H, |aH| = 4, [G : H] = 3, equal numbers of left and right cosets; "Ha = Hb ⇒ a = b" is false.

``solve`` uses Lagrange; ``check`` takes G = A₄ and H its Klein four-subgroup and tests each statement by brute force. The answer is the
tuple of false options. (The parameter is the printed index in option 4.)
"""

from otk.sheets.ssru72745_math._grp import closure, compose, cycle

PARAMS = {"index": 3}
ANSWER = (1,)
VARIANTS = [{"index": 4}, {"index": 2}, {"index": 12}]


def solve(index=3):
    return (1,) + (() if 12 // 4 == index else (4,))


def check(index=3):
    G = sorted(closure([cycle(4, 1, 2, 3), cycle(4, 2, 3, 4)], 4))
    H = closure([compose(cycle(4, 1, 2), cycle(4, 3, 4)), compose(cycle(4, 1, 3), cycle(4, 2, 4))], 4)
    e = tuple(range(4))
    right = {frozenset(compose(h, a) for h in H) for a in G}
    left = {frozenset(compose(a, h) for h in H) for a in G}
    stmts = {
        1: all(a == b for a in G for b in G if {compose(h, a) for h in H} == {compose(h, b) for h in H}),
        2: {compose(h, e) for h in H} == set(H),
        3: all(len({compose(a, h) for h in H}) == 4 for a in G),
        4: len(left) == index,
        5: len(left) == len(right),
    }
    return tuple(k for k, v in stmts.items() if not v)
