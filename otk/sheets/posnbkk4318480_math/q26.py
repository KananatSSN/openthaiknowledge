"""ข้อ 26 — 8 identical balls on the four sides of a square table, each side at least one: 35 compositions; up to rotation there are 10
arrangements, up to rotation and turning over 8. The stem does not say whether a reflection counts as the same, so both are recorded
(rotation only, rotation and reflection).

The answer is (10, 8). ``solve`` uses Burnside's lemma; ``check`` keeps the least form of each composition under the symmetries.
"""

from itertools import product

PARAMS = {"balls": 8, "sides": 4}
ANSWER = (10, 8)
VARIANTS = [{"balls": 6}, {"balls": 10}, {"balls": 5}]
NOTE = "The stem does not say whether a reflected arrangement counts as the same; the solution counts 8 (rotation and reflection)."


def _comps(n, k):
    return [c for c in product(range(1, n + 1), repeat=k) if sum(c) == n]


def solve(balls=8, sides=4):
    from math import comb
    total = comb(balls - 1, sides - 1)
    r1 = 1 if balls % 4 == 0 else 0              # rotation by a quarter turn: all equal
    r2 = comb(balls // 2 - 1, 1) if balls % 2 == 0 else 0     # half turn: a = c, b = d
    rot = (total + 2 * r1 + r2) // 4
    # reflections: through two opposite sides (a, c free, b = d) and through two corners (a = b, c = d)
    side_ref = sum(1 for b in range(1, balls) for a in range(1, balls) if balls - 2 * b - a >= 1)
    corner_ref = r2
    dih = (total + 2 * r1 + r2 + 2 * side_ref + 2 * corner_ref) // 8
    return (rot, dih)


def check(balls=8, sides=4):
    comps = _comps(balls, sides)

    def rots(c):
        return [c[i:] + c[:i] for i in range(len(c))]

    rot = {min(rots(c)) for c in comps}
    dih = {min(rots(c) + rots(c[::-1])) for c in comps}
    return (len(rot), len(dih))
