"""ข้อ 2.2 — K = {e, a, b, c} with every square e and ab = c (the Klein four-group) is isomorphic to {(1), (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)} ≤ S₄.

The answer is that subgroup as image tuples of 1…4. ``solve`` takes Cayley's left-regular representation of K's table (labels in the
given order as points 1…4); ``check`` searches S₄ for the subgroups of order 4 that act without fixed points and match K's table
under some bijection.
"""

from itertools import permutations

from otk.sheets.ssru72745_math._grp import closure, compose, symmetric

TABLE = {("e", x): x for x in "eabc"} | {(x, "e"): x for x in "eabc"} | {
    ("a", "a"): "e", ("a", "b"): "c", ("a", "c"): "b", ("b", "a"): "c", ("b", "b"): "e", ("b", "c"): "a",
    ("c", "a"): "b", ("c", "b"): "a", ("c", "c"): "e"}
PARAMS = {"order": ("e", "a", "b", "c")}
ANSWER = ((1, 2, 3, 4), (2, 1, 4, 3), (3, 4, 1, 2), (4, 3, 2, 1))
VARIANTS = [{"order": ("e", "b", "c", "a")}, {"order": ("a", "e", "c", "b")}, {"order": ("c", "a", "e", "b")}]


def solve(order=("e", "a", "b", "c")):
    pos = {x: i for i, x in enumerate(order)}
    return tuple(sorted(tuple(pos[TABLE[(g, x)]] + 1 for x in order) for g in order))


def check(order=("e", "a", "b", "c")):
    found = set()
    for a in symmetric(4):
        for b in symmetric(4):
            H = closure([a, b], 4)
            if len(H) != 4 or any(h != (0, 1, 2, 3) and any(h[i] == i for i in range(4)) for h in H):
                continue
            els = sorted(H)
            for f in permutations(els):
                m = dict(zip(order, f))
                if all(m[TABLE[(x, y)]] == compose(m[x], m[y]) for x in order for y in order):
                    found.add(tuple(sorted(tuple(v + 1 for v in h) for h in H)))
                    break
    return found.pop() if len(found) == 1 else None
