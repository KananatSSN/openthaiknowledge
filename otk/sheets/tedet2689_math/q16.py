"""ข้อ 16 — 3 + 2 · 53.

``check`` counts the different matches; n is the number of triangles."""
PARAMS = {'n': 54}
ANSWER = 109
VARIANTS = [{'n': 61}]


def solve(n=54):
    return 2 * n + 1


def check(n=54):
    matches = set()
    for k in range(n):
        for pair in ((k, k + 1), (k, k + 2), (k + 1, k + 2)):
            matches.add(pair)
    return len(matches)

