"""ข้อ 3 — Only the two half discs, left and right, move to top and bottom. The answer is the option number.

``check`` mirrors every cell in the slanting diagonal; o holds the options as 5 × 5 pictures."""
PARAMS = {'o': (('x...x', '.x.x.', '..#..', '.x.x.', 'x...x'), ('#...#', '##.##', '#####', '##.##', '#...#'), ('x...x', '.###.', '.###.', '.###.', 'x...x'), ('..#..', '..#..', '#####', '..#..', '..#..'), ('#...#', '.....', '.....', '.....', '#...#'))}
ANSWER = 2
VARIANTS = [{'o': (('x...x', '.x.x.', '..#..', '.x.x.', 'x...x'), ('#...#', '.....', '.....', '.....', '#...#'), ('x...x', '.###.', '.###.', '.###.', 'x...x'), ('..#..', '..#..', '#####', '..#..', '..#..'), ('#...#', '##.##', '#####', '##.##', '#...#'))}]


def solve(o=(('x...x', '.x.x.', '..#..', '.x.x.', 'x...x'), ('#...#', '##.##', '#####', '##.##', '#...#'), ('x...x', '.###.', '.###.', '.###.', 'x...x'), ('..#..', '..#..', '#####', '..#..', '..#..'), ('#...#', '.....', '.....', '.....', '#...#'))):
    changed = []
    for k, g in enumerate(o, 1):
        flipped = [row[::-1] for row in g]
        turned = tuple(''.join(col) for col in zip(*flipped[::-1]))
        if turned != g:
            changed.append(k)
    return changed[0] if len(changed) == 1 else None


def check(o=(('x...x', '.x.x.', '..#..', '.x.x.', 'x...x'), ('#...#', '##.##', '#####', '##.##', '#...#'), ('x...x', '.###.', '.###.', '.###.', 'x...x'), ('..#..', '..#..', '#####', '..#..', '..#..'), ('#...#', '.....', '.....', '.....', '#...#'))):
    bad = {k for k, g in enumerate(o, 1) for r in range(5) for c in range(5) if g[r][c] != g[4 - c][4 - r]}
    return bad.pop() if len(bad) == 1 else None

