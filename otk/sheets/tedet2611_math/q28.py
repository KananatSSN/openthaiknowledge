"""ข้อ 28 — 2 · 2 · 2.

``check`` lists the houses; r is the number of roofs."""
PARAMS = {'r': 2}
ANSWER = 8
VARIANTS = [{'r': 3}]


def solve(r=2):
    return r * 2 * 2


def check(r=2):
    return len({(a, b, c) for a in range(r) for b in range(3, 5) for c in range(5, 7)})

