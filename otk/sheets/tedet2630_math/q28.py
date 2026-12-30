"""ข้อ 28 — Each dot adds two triangles.

``check`` splits the triangles one by one; n is the 10 dots."""
PARAMS = {'n': 10}
ANSWER = 21
VARIANTS = [{'n': 7}]


def solve(n=10):
    return 2 * n + 1


def check(n=10):
    parts = [('A', 'B', 'C')]
    for k in range(n):
        a, b, c = parts.pop(0)
        parts += [(a, b, k), (b, c, k), (a, c, k)]
    return len(parts)

