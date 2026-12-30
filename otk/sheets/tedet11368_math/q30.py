"""ข้อ 30 — Four, also after turning and flipping.

``check`` works with the numbers of the boxes; a and b are the sheets."""
PARAMS = {'a': ('#..#', '#.#.', '.##.', '#..#'), 'b': ('##.#', '#.#.', '.#..', '..##')}
ANSWER = 4
VARIANTS = [{'a': ('#..#', '#.#.', '.##.', '#..#'), 'b': ('##.#', '#...', '....', '..##')}]


def solve(a=('#..#', '#.#.', '.##.', '#..#'), b=('##.#', '#.#.', '.#..', '..##')):
    best = 16
    for t in (b, b[::-1]):
        for _ in range(4):
            t = [''.join(x) for x in zip(*t[::-1])]
            best = min(best, sum(x == y == '#' for r, s in zip(a, t) for x, y in zip(r, s)))
    return best


def check(a=('#..#', '#.#.', '.##.', '#..#'), b=('##.#', '#.#.', '.#..', '..##')):
    dark = [(x, y) for y in range(4) for x in range(4) if b[y][x] == '#']
    moves = [lambda x, y: (x, y), lambda x, y: (3 - x, y), lambda x, y: (x, 3 - y), lambda x, y: (3 - x, 3 - y)]
    moves += [lambda x, y: (y, x), lambda x, y: (3 - y, x), lambda x, y: (y, 3 - x), lambda x, y: (3 - y, 3 - x)]
    counts = []
    for m in moves:
        counts.append(sum(a[v][u] == '#' for u, v in (m(x, y) for x, y in dark)))
    return min(counts)
