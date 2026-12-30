"""ข้อ 4 — 5 · 9.

``check`` adds the rows; w is the 9 stars of the lower edge."""
PARAMS = {'w': 9}
ANSWER = 45
VARIANTS = [{'w': 8}]


def solve(w=9):
    return 5 * w


def check(w=9):
    return len({(r, c) for r in range(5) for c in range(w)})

