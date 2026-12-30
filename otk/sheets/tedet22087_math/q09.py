"""ข้อ 9 — 6 faces and 6 vertices.

``check`` counts them one by one; n is the number of sides of the base."""
PARAMS = {'n': 5}
ANSWER = 12
VARIANTS = [{'n': 6}]


def solve(n=5):
    return 2 * (n + 1)


def check(n=5):
    vertices = {'top'} | {('base', k) for k in range(n)}
    faces = [frozenset(v for v in vertices if v != 'top')] + [frozenset({'top', ('base', k), ('base', (k + 1) % n)}) for k in range(n)]
    return len(vertices) + len(set(faces))

