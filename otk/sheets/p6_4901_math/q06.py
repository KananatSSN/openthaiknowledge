"""ข้อ 6 — figure n is an n × n block of unit squares, whose boundary is 4n, so figure 15 has perimeter 60 (option 3).

The answer is the perimeter of figure n. ``check`` counts unit edges on the block's boundary."""

PARAMS = {'n': 15}
ANSWER = 60
VARIANTS = [{'n': 7}, {'n': 22}, {'n': 3}]
NOTE = 'The figures are read as 1 × 1, 2 × 2, 3 × 3 and 4 × 4 blocks.'


def solve(n=15):
    return 4 * n


def check(n=15):
    cells = {(i, j) for i in range(n) for j in range(n)}
    edges = 0
    for i, j in cells:
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            edges += (i + di, j + dj) not in cells
    return edges
