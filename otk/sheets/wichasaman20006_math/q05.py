"""ข้อ 5 — R₂ − 3R₁ changes only row 2: a = −1 and c = 2 stay, and b − 3a = 7 gives b = 4; a + b + c = 5.

The printed result's third column is (at, bt, ct) after R₂ − kR₁. ``check`` searches integer a, b, c and applies the
row operation."""

PARAMS = {'at': -1, 'bt': 7, 'ct': 2, 'k': 3}
ANSWER = 5
VARIANTS = [{'at': 2, 'bt': -1, 'ct': 0}, {'at': 0, 'bt': 4, 'ct': -3}, {'at': 3, 'bt': 3, 'ct': 1}]


def solve(at=-1, bt=7, ct=2, k=3):
    a, c = at, ct
    b = bt + k * a
    return a + b + c


def check(at=-1, bt=7, ct=2, k=3):
    hits = []
    for a in range(-30, 31):
        for b in range(-30, 31):
            for c in range(-30, 31):
                M = [[1, 2, a], [3, 1, b], [-1, 0, c]]
                M[1] = [y - k * x for x, y in zip(M[0], M[1])]
                if (M[0][2], M[1][2], M[2][2]) == (at, bt, ct):
                    hits.append(a + b + c)
    return hits[0] if len(hits) == 1 else None
