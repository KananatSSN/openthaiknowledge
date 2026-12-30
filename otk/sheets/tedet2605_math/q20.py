"""ข้อ 20 — 4 % are 30 pupils, so 750 voted and 52 % are 390.

``check`` tries the numbers; p is the 48."""
PARAMS = {'p': 48}
ANSWER = 390
VARIANTS = [{'p': 45}]


def solve(p=48):
    return 30 * (100 - p) // (100 - 2 * p)


def check(p=48):
    return next(y for y in range(31, 5000) if 100 * (y - 30) == p * (2 * y - 30))

