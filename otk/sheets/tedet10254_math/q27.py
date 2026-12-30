"""ข้อ 27 — 10 corners and 13 sides with 14 trees each.

``check`` puts the trees on the plan; m is the bound."""
PARAMS = {'m': 200}
ANSWER = 16
VARIANTS = [{'m': 150}]


def solve(m=200):
    return 2 + (m - 1 - 10) // 13


def check(m=200):
    squares = [(0, 0), (1, 0), (2, 0), (1, 1)]
    best = 0
    for n in range(2, 30):
        k = n - 1
        trees = {(k * x + a, k * y + b) for x, y in squares for a in range(k + 1) for b in range(k + 1) if a in (0, k) or b in (0, k)}
        if len(trees) < m:
            best = n
    return best

