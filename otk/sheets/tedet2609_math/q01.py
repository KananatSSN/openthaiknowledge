"""ข้อ 1 — 480 + 135.

``check`` counts back; d is the 135."""
PARAMS = {'d': 135}
ANSWER = 615
VARIANTS = [{'d': 148}]


def solve(d=135):
    return 480 + d


def check(d=135):
    return next(v for v in range(480, 1000) if v - d == 480)

