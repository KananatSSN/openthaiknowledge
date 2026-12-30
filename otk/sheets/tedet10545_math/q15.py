"""ข้อ 15 — The horizontal axis needs 4 squares, the others 6.

``check`` counts the pairs of mirror squares that differ; s lists the shaded squares."""
PARAMS = {'s': [(0, 3), (1, 1), (2, 4), (3, 2), (3, 4), (5, 0), (5, 3), (5, 5)]}
ANSWER = 4
VARIANTS = [{'s': [(0, 3), (1, 1), (2, 4), (3, 2), (3, 4), (5, 0), (5, 5)]}]


def solve(s=[(0, 3), (1, 1), (2, 4), (3, 2), (3, 4), (5, 0), (5, 3), (5, 5)]):
    s = set(map(tuple, s))
    flips = (lambda r, c: (r, 5 - c), lambda r, c: (5 - r, c), lambda r, c: (c, r), lambda r, c: (5 - c, 5 - r))
    return min(len({f(*p) for p in s} - s) for f in flips)


def check(s=[(0, 3), (1, 1), (2, 4), (3, 2), (3, 4), (5, 0), (5, 3), (5, 5)]):
    g = [[int([r, c] in [list(p) for p in s]) for c in range(6)] for r in range(6)]
    turned = [list(k) for k in zip(*g)]
    back = [[g[5 - c][5 - r] for c in range(6)] for r in range(6)]
    mirrors = ([row[::-1] for row in g], g[::-1], turned, back)
    return min(sum(g[r][c] != m[r][c] for r in range(6) for c in range(6)) // 2 for m in mirrors)

