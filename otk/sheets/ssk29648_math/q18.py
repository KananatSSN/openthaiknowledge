"""ข้อ 1.18 — level k has 2(k − 1) squares (2 units) and two edge triangles (1 unit): 4(k − 1) + 2; over 30 levels 4 × 435 + 60 = 1800.

The answer is the area. ``check`` adds level by level."""

PARAMS = {'levels': 30, 'sq': 2, 'tri': 1}
ANSWER = 1800
VARIANTS = [{'levels': 20}, {'sq': 3}, {'tri': 2}]
NOTE = 'The pattern is read from the figure as the transcript describes it.'


def solve(levels=30, sq=2, tri=1):
    return sq * (levels - 1) * levels + 2 * tri * levels


def check(levels=30, sq=2, tri=1):
    return sum(sq * 2 * (k - 1) + 2 * tri for k in range(1, levels + 1))
