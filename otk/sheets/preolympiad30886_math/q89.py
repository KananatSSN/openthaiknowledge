"""ข้อ 89 — The box is a cube of edge 10 without a lid: 5 faces of 100 make 500.

``check`` adds the base and the band round the sides."""

PARAMS = {'edge': 10}
ANSWER = 500
VARIANTS = [{'edge': 4}, {'edge': 7}, {'edge': 12}]


def solve(edge=10):
    return 5 * edge * edge


def check(edge=10):
    base = edge * edge
    band = (4 * edge) * edge
    return base + band
