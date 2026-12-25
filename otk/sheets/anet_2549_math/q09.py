"""ข้อ 9 — xy² = x for every y needs x = 0, which is not in 𝒰: choice 3 is false. 1: x < 0; 2: y² > 0; 4: x = 1.

``U`` is the universe. The answer lists the false sentences. ``check`` runs through all pairs."""
PARAMS = {'U': (-3, -2, -1, 1, 2, 3)}
ANSWER = (3,)
VARIANTS = [{'U': (0, 1, 2)}, {'U': (-1, 1)}, {'U': (-2, 2, 3)}]


def solve(U):
    right = (min(U) < 0, 0 not in U, 0 in U or set(U) <= {1, -1}, 1 in U or -1 in U or set(U) == {0})
    return tuple(i for i, r in enumerate(right, 1) if not r)


def check(U):
    rules = (lambda x, y: x + y < y, lambda x, y: x - y * y < x, lambda x, y: x * y * y == x, lambda x, y: x * x * y == y)
    return tuple(i for i, r in enumerate(rules, 1) if not any(all(r(x, y) for y in U) for x in U))
