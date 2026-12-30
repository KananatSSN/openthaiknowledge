"""ข้อ 5 — Line 2 is perpendicular: 2 · 90.

``check`` compares the shifts; d lists how far each line leans."""
PARAMS = {'d': (55, 0, 38, 88, -16)}
ANSWER = 180
VARIANTS = [{'d': (55, 38, 0, 88, -16)}]


def solve(d=(55, 0, 38, 88, -16)):
    return (min(range(5), key=lambda k: abs(d[k])) + 1) * 90


def check(d=(55, 0, 38, 88, -16)):
    squares = [130 ** 2 + x * x for x in d]
    k = squares.index(min(squares))
    return (k + 1) * 90 if squares[k] == 130 ** 2 else None

