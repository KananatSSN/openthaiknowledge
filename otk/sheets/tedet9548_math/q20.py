"""ข้อ 20 — 10 cm and 8 cm for every further circle.

``check`` draws one circle after another; w is the length."""
PARAMS = {'w': 58}
ANSWER = 7
VARIANTS = [{'w': 75}]


def solve(w=58):
    return 1 + (w - 10) // 8


def check(w=58):
    centre, n = 5, 0
    while centre + 5 <= w:
        n += 1
        centre += 18 - 5 - 5
    return n

