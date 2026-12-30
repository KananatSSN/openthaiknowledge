"""ข้อ 9 — 28 rows of 22.

``check`` counts the seats row by row; e is the last row."""
PARAMS = {'e': 65}
ANSWER = 616
VARIANTS = [{'e': 60}]


def solve(e=65):
    return (e - 38 + 1) * 22


def check(e=65):
    return sum(22 for row in range(1, 200) if 38 <= row <= e)

