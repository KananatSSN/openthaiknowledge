"""ข้อ 21 — 2 · 36 − 45.

``check`` lets the birds lift a leg one by one; n is the 45 legs."""
PARAMS = {'n': 45}
ANSWER = 27
VARIANTS = [{'n': 50}]


def solve(n=45):
    return 2 * 36 - n


def check(n=45):
    return next(x for x in range(37) if x + 2 * (36 - x) == n)

