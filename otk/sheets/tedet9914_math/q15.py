"""ข้อ 15 — 10 games; 3w + (10 − w) = 16 gives w = 3.

``check`` tries the numbers; n is the 16."""
PARAMS = {'n': 16}
ANSWER = 3
VARIANTS = [{'n': 32}]


def solve(n=16):
    games = (24 + n) // 4
    return (n - games) // 2


def check(n=16):
    return next(w for w in range(50) for v in range(50) if 3 * w + v == n and 3 * v + w == 24)

