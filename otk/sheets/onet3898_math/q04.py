"""ข้อ 4 — 264 · 12/8 = 396 trees with 22 kg each: 8712.

``check`` adds the trees in groups of 8 and 12; m is the 264."""
PARAMS = {'m': 264}
ANSWER = 8712
VARIANTS = [{'m': 320}]


def solve(m=264):
    return m * 3 // 2 * 22


def check(m=264):
    kg = 0
    while m > 0:
        m, kg = m - 8, kg + 12 * 22
    return kg

