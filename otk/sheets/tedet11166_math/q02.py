"""ข้อ 2 — 950 − 550.

``check`` compares all pairs; m lists the millilitres."""
PARAMS = {'m': (700, 550, 800, 950)}
ANSWER = 400
VARIANTS = [{'m': (700, 550, 800, 900)}]


def solve(m=(700, 550, 800, 950)):
    return max(m) - min(m)


def check(m=(700, 550, 800, 950)):
    return max(a - b for a in m for b in m)

