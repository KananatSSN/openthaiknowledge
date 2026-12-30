"""ข้อ 13 — The shaded cells move to 1, 2, 7, 4, 5 and 9.

``check`` turns the board clockwise instead of the sheet; g is the board."""
PARAMS = {'g': ((7, 3, 9), (2, 4, 5), (1, 8, 6))}
ANSWER = 28
VARIANTS = [{'g': ((7, 3, 9), (2, 8, 5), (1, 4, 6))}]


def solve(g=((7, 3, 9), (2, 4, 5), (1, 8, 6))):
    shade = {(0, 0), (0, 1), (0, 2), (1, 1), (2, 1), (2, 2)}
    return sum(g[2 - c][r] for r, c in shade)


def check(g=((7, 3, 9), (2, 4, 5), (1, 8, 6))):
    board = [row[::1] for row in zip(*g[::-1])]  # a quarter turn clockwise
    mask = ('###', '.#.', '.##')
    return sum(board[r][c] for r in range(3) for c in range(3) if mask[r][c] == '#')

