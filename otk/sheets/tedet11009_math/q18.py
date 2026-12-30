"""ข้อ 18 — 1000 − (3 · 90 − 2 · 27).

``check`` counts small cubes with an edge of half a centimetre; w is the 3 cm."""
PARAMS = {'w': 3}
ANSWER = 784
VARIANTS = [{'w': 4}]


def solve(w=3):
    return 1000 - 30 * w * w + 2 * w ** 3


def check(w=3):
    hole = [abs(2 * k + 1 - 20) < 2 * w for k in range(20)]
    left = sum(hole[x] + hole[y] + hole[z] < 2 for x in range(20) for y in range(20) for z in range(20))
    return left / 8

