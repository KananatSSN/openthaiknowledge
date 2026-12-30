"""ข้อ 19 — 4(n − 1) = 48, so 13 · 13.

``check`` counts the border tiles; b is their number."""
PARAMS = {'b': 48}
ANSWER = 169
VARIANTS = [{'b': 36}]


def solve(b=48):
    return (b // 4 + 1) ** 2


def check(b=48):
    return next(n * n for n in range(2, 99) if sum(x in (0, n - 1) or y in (0, n - 1) for x in range(n) for y in range(n)) == b)

