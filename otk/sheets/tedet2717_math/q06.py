"""ข้อ 6 — Not the parallelogram and not N.

``check`` folds small pictures of the figures; s lists the figures."""
PARAMS = {'s': ('triangle', 'parallelogram', 'half disc', 'flag', 'N', 'circles', 'M')}
ANSWER = 5
VARIANTS = [{'s': ('triangle', 'half disc', 'half disc', 'flag', 'N', 'circles', 'M')}]


PICTURE = {'triangle': ('#####', '#####', '.###.', '.###.', '..#..'), 'parallelogram': ('.....', '.####', '.###.', '####.', '.....'),
           'half disc': ('.....', '.###.', '#####', '#####', '.....'), 'flag': ('#####', '####.', '###..', '####.', '#####'),
           'N': ('#...#', '##..#', '#.#.#', '#..##', '#...#'), 'circles': ('.###.', '#...#', '#####', '#...#', '.###.'),
           'M': ('#...#', '##.##', '#.#.#', '#...#', '#...#')}


def solve(s=('triangle', 'parallelogram', 'half disc', 'flag', 'N', 'circles', 'M')):
    return sum(x not in ('parallelogram', 'N') for x in s)


def check(s=('triangle', 'parallelogram', 'half disc', 'flag', 'N', 'circles', 'M')):
    count = 0
    for x in s:
        g = PICTURE[x]
        n = range(5)
        turned = [''.join(g[c][r] for c in n) for r in n]
        other = [''.join(g[4 - c][4 - r] for c in n) for r in n]
        count += any(m == list(g) for m in ([row[::-1] for row in g], list(g[::-1]), turned, other))
    return count

