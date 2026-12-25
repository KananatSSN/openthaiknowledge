"""ข้อ 1 — choice 4 fails for y = x. 1 holds with x = −2, y = 1; 2 with x = −2; 3 with y = x.

``U`` is the universe. The answer lists the false sentences. ``check`` runs through all pairs."""
PARAMS = {'U': (-2, -1, 1, 2)}
ANSWER = (4,)
VARIANTS = [{'U': (1, 2)}, {'U': (-1, 1, 2)}, {'U': (-3, 1, 3)}]


def solve(U):
    lo, hi = min(U), max(U)                               # only the least x can satisfy x ≤ y for all y
    right = (any(x <= 0 and -x - 1 in U for x in U), lo + hi <= 0, True, False)
    return tuple(i for i, r in enumerate(right, 1) if not r)


def check(U):
    right = (any(x <= 0 and abs(x) == y + 1 for x in U for y in U), any(all(x <= y and -(x + y) >= 0 for y in U) for x in U),
             all(any(x + y == 0 or x - y == 0 for y in U) for x in U), all(abs(x) < abs(y) or abs(x) > abs(y) for x in U for y in U))
    return tuple(i for i, r in enumerate(right, 1) if not r)
