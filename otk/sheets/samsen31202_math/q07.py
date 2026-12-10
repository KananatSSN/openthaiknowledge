"""ข้อ 7 — 17.6/4.4 = 4 and 28.6/4.4 = 6.5, so 4 × 6 = 24 squares.

The answer is the number of squares. Lengths are in millimetres. ``check`` places squares along each side."""

PARAMS = {'w': 176, 'ln': 286, 's': 44}
ANSWER = 24
VARIANTS = [{'s': 22}, {'ln': 300}, {'w': 200, 's': 50}]


def solve(w=176, ln=286, s=44):
    return (w // s) * (ln // s)


def check(w=176, ln=286, s=44):
    cols, x = 0, 0
    while x + s <= w:
        x += s
        cols += 1
    rows, y = 0, 0
    while y + s <= ln:
        y += s
        rows += 1
    return cols * rows
