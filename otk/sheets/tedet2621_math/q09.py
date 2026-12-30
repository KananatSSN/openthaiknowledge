"""ข้อ 9 — The fifth row has six shaded cells side by side.

``check`` grows lines from every shaded cell in all directions; g is the picture."""
PARAMS = {'g': ('....#####', '###.#...#', '..#####.#', '##...#..#', '..######.', '###.####.', '.#..#####', '.####.#.#', '###..####')}
ANSWER = 6
VARIANTS = [{'g': ('....#####', '###.#...#', '..#####.#', '##...#..#', '..#######', '###.####.', '.#..#####', '.####.#.#', '###..####')}]


def solve(g=('....#####', '###.#...#', '..#####.#', '##...#..#', '..######.', '###.####.', '.#..#####', '.####.#.#', '###..####')):
    lines = list(g) + [''.join(c) for c in zip(*g)]
    return max(len(run) for w in lines for run in w.split('.'))


def check(g=('....#####', '###.#...#', '..#####.#', '##...#..#', '..######.', '###.####.', '.#..#####', '.####.#.#', '###..####')):
    best = 0
    for r in range(9):
        for c in range(9):
            for a, b in ((0, 1), (1, 0), (1, 1), (1, -1)):
                n, x, y = 0, r, c
                while 0 <= x < 9 and 0 <= y < 9 and g[x][y] == '#':
                    n, x, y = n + 1, x + a, y + b
                best = max(best, n)
    return best

