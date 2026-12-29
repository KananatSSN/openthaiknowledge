"""ข้อ 10 — 1.545 − 1.345 = 0.2.

``check`` takes the step between the lower ends."""
PARAMS = {'ends': ((1.35, 1.54), (1.55, 1.74))}
ANSWER = 0.2
VARIANTS = [{'ends': ((1.35, 1.44), (1.45, 1.54))}]


def solve(ends=((1.35, 1.54), (1.55, 1.74))):
    gap = ends[1][0] - ends[0][1]
    return ends[0][1] - ends[0][0] + gap


def check(ends=((1.35, 1.54), (1.55, 1.74))):
    return ends[1][0] - ends[0][0]
