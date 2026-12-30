"""ข้อ 14 — It ends in row 1, column 2.

``check`` turns with a table of directions; s lists the places of the numbers."""
PARAMS = {'s': [(1, 2), (2, 3), (2, 4), (3, 4), (4, 4)]}
ANSWER = 1
VARIANTS = [{'s': [(2, 3), (2, 4), (3, 4), (4, 4), (1, 2)]}]


def solve(s=[(1, 2), (2, 3), (2, 4), (3, 4), (4, 4)]):
    # row 3, column 1, as 1 − 3i
    at, way = 1 - 3j, -1j
    for _ in range(3):
        at += way
        way *= 1j
        at += way
    way *= -1j
    at += way
    return [tuple(x) for x in s].index((round(-at.imag), round(at.real))) + 1


def check(s=[(1, 2), (2, 3), (2, 4), (3, 4), (4, 4)]):
    steps, d = [(0, 1), (1, 0), (0, -1), (-1, 0)], 0
    row, column = 3, 1
    for c in 'R' + 'FLF' * 3 + 'RF':
        if c == 'F':
            row, column = row + steps[d][0], column + steps[d][1]
            assert 1 <= row <= 4 and 1 <= column <= 4
        else:
            d = (d + (1 if c == 'R' else 3)) % 4
    return next(k for k, (r, c) in enumerate(s, 1) if r == row and c == column)

