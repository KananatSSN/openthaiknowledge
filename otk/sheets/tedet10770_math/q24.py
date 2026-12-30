"""ข้อ 24 — 12 quarter turns, so the picture looks as before. The answer is the option number.

``check`` rolls the tile around the square; o lists the rows of the pictures."""
PARAMS = {'o': ['001010111', '100110101', '111010100', '101011001', '001011101']}
ANSWER = 1
VARIANTS = [{'o': ['100110101', '111010100', '101011001', '001011101', '001010111']}]


def solve(o=['001010111', '100110101', '111010100', '101011001', '001011101']):
    turn = lambda t: ''.join(t[3 * (2 - c) + r] for r in range(3) for c in range(3))
    tile = '001010111'
    assert turn(tile) == '100110101'
    # three places on a side: 2 rolls and a half turn around the corner, on three sides
    for _ in range(3 * (15 // 5 - 1 + 2)):
        tile = turn(tile)
    return o.index(tile) + 1


def check(o=['001010111', '100110101', '111010100', '101011001', '001011101']):
    # each cell as a point; the square is 0 to 6 and a tile 2 wide, so a cell is at the middle plus (a, b)
    points = [(7 + 2 * a / 3, 5 - 2 * b / 3) for b, row in ((-1, '001'), (0, '010'), (1, '111')) for a, c in zip((-1, 0, 1), row) if c == '1']
    # corners where the tile turns, with the number of quarter turns
    pivots = [((6, 4), 1), ((6, 2), 1), ((6, 0), 2), ((4, 0), 1), ((2, 0), 1), ((0, 0), 2), ((0, 2), 1), ((0, 4), 1), ((0, 6), 2)]
    for (x, y), n in pivots:
        for _ in range(n):
            points = [(x + (b - y), y - (a - x)) for a, b in points]
    assert all(0 < a < 2 and 6 < b < 8 for a, b in points)
    cells = {(round((a - 1) * 1.5) + 1, 1 - round((b - 7) * 1.5)) for a, b in points}
    picture = ''.join('01'[(c, r) in cells] for r in range(3) for c in range(3))
    return next(k for k, t in enumerate(o, 1) if t == picture)

