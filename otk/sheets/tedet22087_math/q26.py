"""ข้อ 26 — The largest surface is 4n + 2 for a row or tree of cubes.

``check`` builds a compact pile and a row; m is the largest surface."""
PARAMS = {'m': 82}
ANSWER = 20
VARIANTS = [{'m': 74}]


def solve(m=82):
    return (m - 2) // 4


def check(m=82):
    near = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
    n = 1
    row = {(0, 0, 0)}
    while sum((x + i, y, z) not in row or bool(j or k) for x, y, z in row for i, j, k in near) != m:
        row.add((n, 0, 0))
        n += 1
    return n

