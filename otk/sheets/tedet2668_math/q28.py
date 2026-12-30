"""ข้อ 28 — 14 and 16 sides, 150 ÷ 30 = 5 cm.

``check`` draws both figures on small squares and counts the edge; t is the sum of the perimeters."""
PARAMS = {'t': 150}
ANSWER = 20
VARIANTS = [{'t': 180}]


def solve(t=150):
    maxs = 2 * (4 + 3)                        # the widest row and three rows
    teddys = 4 * 9 - 2 * 10                   # ten full sides touch
    return 4 * t // (maxs + teddys)


def check(t=150):
    one = [(3, 0), (7, 0), (0, 4), (4, 4), (8, 4), (12, 4), (1, 8), (5, 8), (9, 8)]
    two = [(8, 0), (4, 4), (8, 4), (0, 8), (4, 8), (8, 8), (12, 2), (12, 6), (16, 4)]
    edge = 0
    for tiles in (one, two):
        small = {(x + i, y + j) for x, y in tiles for i in range(4) for j in range(4)}
        assert len(small) == 9 * 16
        edge += sum((x + a, y + b) not in small for x, y in small for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    return 4 * t * 4 / edge

