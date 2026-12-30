"""ข้อ 3 — 15 spaces for 30 pupils.

``check`` tries the scale; t is the number of pupils."""
PARAMS = {'t': 30}
ANSWER = 2
VARIANTS = [{'t': 45}]


def solve(t=30):
    return t // (2 + 4 + 3 + 5 + 1)


def check(t=30):
    return next(v for v in range(1, t + 1) if sum(v * b for b in (2, 4, 3, 5, 1)) == t)

