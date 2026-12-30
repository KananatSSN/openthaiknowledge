"""ข้อ 8 — 36 less 14, 14 and the 6 on both.

``check`` turns the rows as text; g is the picture."""
PARAMS = {'g': ('......', '###.#.', '#...##', '#...##', '###.#.', '......')}
ANSWER = 14
VARIANTS = [{'g': ('......', '###.#.', '#...##', '#...#.', '###.#.', '......')}]


def solve(g=('......', '###.#.', '#...##', '#...##', '###.#.', '......')):
    dark = {(r, c) for r in range(6) for c in range(6) if g[r][c] == '#'}
    return 36 - len(dark | {(5 - c, r) for r, c in dark})


def check(g=('......', '###.#.', '#...##', '#...##', '###.#.', '......')):
    turned = [''.join(t) for t in zip(*g)][::-1]
    return sum(a == b == '.' for x, y in zip(g, turned) for a, b in zip(x, y))

