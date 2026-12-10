"""ข้อ 2.4 — Cayley's theorem for G = {1, i, −1, −i} (points 1, 2, 3, 4 in that order): left multiplication by i is (1 2 3 4), so G ≅
{e, (1 2 3 4), (1 3)(2 4), (1 4 3 2)} ≤ S₄.

The answer is that subgroup as image tuples. ``order`` lists the elements' order as points (printed: 1, i, −1, −i). ``solve`` builds
the left-regular permutations by complex multiplication; ``check`` searches S₄ for a subgroup acting without fixed points on which
"the element sending point 1 to g's point" respects the multiplication.
"""

from otk.sheets.ssru72745_math._grp import closure, compose, symmetric

PARAMS = {"order": (1, 1j, -1, -1j)}
ANSWER = ((1, 2, 3, 4), (2, 3, 4, 1), (3, 4, 1, 2), (4, 1, 2, 3))
VARIANTS = [{"order": (1, -1, 1j, -1j)}, {"order": (1j, 1, -1j, -1)}, {"order": (-1j, -1, 1j, 1)}]


def _idx(order, z):
    return min(range(4), key=lambda k: abs(order[k] - z))


def solve(order=(1, 1j, -1, -1j)):
    return tuple(sorted(tuple(_idx(order, g * x) + 1 for x in order) for g in order))


def check(order=(1, 1j, -1, -1j)):
    one = _idx(order, 1)
    found = set()
    for a in symmetric(4):
        for b in symmetric(4):
            H = closure([a, b], 4)
            if len(H) != 4 or any(h != (0, 1, 2, 3) and any(h[i] == i for i in range(4)) for h in H):
                continue
            f = {g: next(h for h in H if h[one] == _idx(order, g)) for g in order}
            if all(f[order[_idx(order, g * k)]] == compose(f[g], f[k]) for g in order for k in order):
                found.add(tuple(sorted(tuple(v + 1 for v in h) for h in H)))
    return found.pop() if len(found) == 1 else None
