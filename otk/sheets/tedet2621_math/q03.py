"""ข้อ 3 — Steps of five.

``check`` looks for the middle of the neighbours; e is the last number 77."""
PARAMS = {'e': 77}
ANSWER = 72
VARIANTS = [{'e': 69}]


def solve(e=77):
    return e - (e - 57) // 4


def check(e=77):
    for b in range(57, e):
        a = 2 * 57 - 57 + (b - 57) // 3
        row = [57, a, (57 + e) // 2, b, e]
        if len({y - x for x, y in zip(row, row[1:])}) == 1:
            return b
    return None

