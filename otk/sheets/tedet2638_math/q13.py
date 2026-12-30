"""ข้อ 13 — 66, 56, 72, 88, 70, 90, 110, 60, 84 and 132.

``check`` tests every empty place; m is the column 9 of the star."""
PARAMS = {'m': 9}
ANSWER = 10
VARIANTS = [{'m': 7}]


def solve(m=9):
    given = {(2, 1), (2, 3), (2, 5), (2, 11), (4, 1), (4, 3), (6, 1), (6, 3), (8, 1), (10, 1), (10, 5), (12, 1), (12, 3), (12, 9), (6, m)}
    return sum((r, c) not in given and r * c > 6 * m for r in range(2, 13, 2) for c in range(1, 12, 2))


def check(m=9):
    table = {2: (7, 9), 4: (5, 7, 9, 11), 6: (5, 7, 9, 11), 8: (3, 5, 7, 9, 11), 10: (3, 7, 9, 11), 12: (5, 7, 11)}
    star = sum([6] * m)
    return len([r * c for r, row in table.items() for c in row if r * c > star])

