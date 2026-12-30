"""ข้อ 5 — 3 + 7 · 7 = 52 and 62 − 7 · 8 = 6. The answer is the pair (male, female).

``check`` goes week by week; w is the 8."""
PARAMS = {'w': 8}
ANSWER = (52, 6)
VARIANTS = [{'w': 7}]


def solve(w=8):
    return (7 * w - 4, 70 - 8 * w)


def check(w=8):
    m, f = 3, 62
    for _ in range(w - 1):
        m, f = m + 7, f - 8
    return (m, f)

