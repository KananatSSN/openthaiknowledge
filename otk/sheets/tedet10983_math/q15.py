"""ข้อ 15 — 36 m around.

``check`` walks around; n is the length."""
PARAMS = {'n': 12}
ANSWER = 12
VARIANTS = [{'n': 15}]


def solve(n=12):
    return 2 * (n + 6) // 3


def check(n=12):
    trees = {(x, y) for x in range(0, n + 1, 3) for y in range(0, 7, 3) if x in (0, n) or y in (0, 6)}
    return len(trees)

