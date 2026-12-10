"""ข้อ 18 — a 6 × 6 × 6 cube has 12·4 = 48 small cubes with two red faces and 4³ = 64 with none: 16 fewer (option 4).

The answer is (two-face) − (unpainted). ``check`` paints every cube."""

PARAMS = {'n': 6}
ANSWER = -16
VARIANTS = [{'n': 5}, {'n': 8}, {'n': 4}]


def solve(n=6):
    return 12 * (n - 2) - (n - 2) ** 3


def check(n=6):
    from itertools import product
    faces = lambda c: sum((x == 0) + (x == n - 1) for x in c)
    cs = list(product(range(n), repeat=3))
    return sum(faces(c) == 2 for c in cs) - sum(faces(c) == 0 for c in cs)
