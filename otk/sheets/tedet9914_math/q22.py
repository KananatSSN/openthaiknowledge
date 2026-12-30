"""ข้อ 22 — Rows are 6 cm apart: 12 rows with 11 and 10 cans, 126 in a layer and 4 layers.

``check`` places row after row; h is the 11 of the height."""
PARAMS = {'h': 11}
ANSWER = 504
VARIANTS = [{'h': 22}]


def solve(h=11):
    rows = 1 + int((44 * 1.73 - 4 * 1.73) / 6)
    return (rows * 21 + rows % 2) // 2 * (44 // h)


def check(h=11):
    layer, y, k = 0, 2 * 1.73, 0
    while y + 2 * 1.73 <= 44 * 1.73:
        x = 2 + 2 * (k % 2)                  # in units of the root of 3
        while x + 2 <= 44:
            layer += 1
            x += 4
        y, k = y + 6, k + 1
    return layer * (44 // h)

