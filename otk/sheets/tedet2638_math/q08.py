"""ข้อ 8 — 90,000 cm.

``check`` adds the way of 100 steps; n is the 2,000 steps."""
PARAMS = {'n': 2000}
ANSWER = 900
VARIANTS = [{'n': 1600}]


def solve(n=2000):
    return 45 * n // 100


def check(n=2000):
    metres = 0
    for _ in range(n // 100):
        metres += 45
    return metres

