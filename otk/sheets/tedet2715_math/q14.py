"""ข้อ 14 — Bus, envelope, cross, train and H in its frame.

``check`` folds small pictures of the signs; s lists the signs."""
PARAMS = {'s': ('bus', 'school', 'P', 'envelope', 'cross', 'temple', 'train', 'H')}
ANSWER = 5
VARIANTS = [{'s': ('bus', 'school', 'P', 'envelope', 'cross', 'temple', 'train', 'P')}]


SIGN = {'bus': ('.###.', '#...#', '#####', '#.#.#', '.#.#.'), 'school': ('..##.', '..#..', '..#..', '#####', '#####'),
        'P': ('####.', '#..#.', '####.', '#....', '#....'), 'envelope': ('#####', '##.##', '#.#.#', '##.##', '#####'),
        'cross': ('..#..', '..#..', '#####', '..#..', '..#..'), 'temple': ('#.###', '#.#..', '#####', '..#.#', '###.#'),
        'train': ('#####', '#...#', '#...#', '#####', '.#.#.'), 'H': ('#...#', '#...#', '#####', '#...#', '#...#')}


def solve(s=('bus', 'school', 'P', 'envelope', 'cross', 'temple', 'train', 'H')):
    return sum(x in ('bus', 'envelope', 'cross', 'train', 'H') for x in s)


def check(s=('bus', 'school', 'P', 'envelope', 'cross', 'temple', 'train', 'H')):
    count = 0
    for x in s:
        g = SIGN[x]
        n = range(5)
        slanting = [''.join(g[c][r] for c in n) for r in n]
        other = [''.join(g[4 - c][4 - r] for c in n) for r in n]
        count += any(m == list(g) for m in ([row[::-1] for row in g], list(g[::-1]), slanting, other))
    return count

