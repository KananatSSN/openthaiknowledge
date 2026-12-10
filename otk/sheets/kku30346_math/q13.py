"""ข้อ 13 — S = [0, 3]², shifted twice by MN = (2, 1): S₁ = [2, 5] × [1, 4], S₂ = [4, 7] × [2, 5]. Each holds 16 lattice points;
S ∩ S₁ and S₁ ∩ S₂ hold 6 each and S ∩ S₂ none: 48 − 12 = 36.

The answer is the count. ``solve`` uses inclusion-exclusion; ``check`` collects the points."""

PARAMS = {'side': 3, 'v': (2, 1)}
ANSWER = 36
VARIANTS = [{'v': (1, 1)}, {'side': 4}, {'v': (4, 0)}]


def solve(side=3, v=(2, 1)):
    def inter(d):
        w = max(0, side - abs(d[0]) + 1)
        h = max(0, side - abs(d[1]) + 1)
        return w * h

    one = (side + 1) ** 2
    a, b = v, (2 * v[0], 2 * v[1])
    triple = inter(b) if inter(b) else 0
    return 3 * one - 2 * inter(a) - inter(b) + triple


def check(side=3, v=(2, 1)):
    pts = set()
    for k in range(3):
        for x in range(side + 1):
            for y in range(side + 1):
                pts.add((x + k * v[0], y + k * v[1]))
    return len(pts)
