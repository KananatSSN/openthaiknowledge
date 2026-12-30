"""ข้อ 25 — Squares white on both flipped sheets.

``check`` follows each square back to the sheet; g lists the rows, 1 being shaded."""
PARAMS = {'g': ['1001', '0110', '1100', '0011']}
ANSWER = 4
VARIANTS = [{'g': ['1001', '0110', '1000', '0001']}]


def solve(g=['1001', '0110', '1100', '0011']):
    side = [r[::-1] for r in g]
    over = g[::-1]
    return sum(a == b == '0' for x, y in zip(side, over) for a, b in zip(x, y))


def check(g=['1001', '0110', '1100', '0011']):
    dark = {(r, c) for r in range(4) for c in range(4) if g[r][c] == '1'}
    return 16 - len({(r, 3 - c) for r, c in dark} | {(3 - r, c) for r, c in dark})

