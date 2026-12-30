"""ข้อ 1 — 2 · 3.14 · 100.

``check`` works with the diameter; r is the radius."""
PARAMS = {'r': 100}
ANSWER = 628
VARIANTS = [{'r': 50}]


def solve(r=100):
    return 2 * 314 * r // 100


def check(r=100):
    return round((r + r) * 3.14, 6)

