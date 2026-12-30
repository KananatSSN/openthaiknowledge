"""ข้อ 26 — 30 + 24 + 24.

``check`` adds the parts on each face; w is the width 9."""
PARAMS = {'w': 9}
ANSWER = 78
VARIANTS = [{'w': 7}]


def solve(w=9):
    return 2 * (12 + 3) + 2 * 2 * (w + 3)


def check(w=9):
    top = 12 + w + w
    front_and_back = 3 + 3
    sides = 4 * 3
    return 2 * top + front_and_back + sides

