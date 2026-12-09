"""ข้อ 4 — 860 eggs a day are 80% of the hens (one egg each): 1075 hens.

The answer is the number of hens. ``check`` searches."""

PARAMS = {'eggs': 860, 'pct': 80}
ANSWER = 1075
VARIANTS = [{'eggs': 400}, {'pct': 50}, {'eggs': 96, 'pct': 75}]


def solve(eggs=860, pct=80):
    return eggs * 100 // pct


def check(eggs=860, pct=80):
    return next(n for n in range(1, 10 ** 6) if n * pct == eggs * 100)
