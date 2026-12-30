"""ข้อ 3 — 18 + 12 edges and 12 + 8 corners.

``check`` builds the prisms from their faces; n is the 6 sides of the first prism."""
PARAMS = {'n': 6}
ANSWER = 10
VARIANTS = [{'n': 5}]


def solve(n=6):
    return (3 * n + 3 * 4) - (2 * n + 2 * 4)


def check(n=6):
    difference = 0
    for k in (n, 4):
        lower = [(i, 0) for i in range(k)]
        upper = [(i, 1) for i in range(k)]
        faces = [lower, upper] + [[(i, 0), ((i + 1) % k, 0), ((i + 1) % k, 1), (i, 1)] for i in range(k)]
        edges = {frozenset((f[j - 1], f[j])) for f in faces for j in range(len(f))}
        difference += len(edges) - len(lower + upper)
    return difference

