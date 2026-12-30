"""ข้อ 5 — The stars show at the left, right and lower hole. The answer is the option number.

``check`` lays card A over the picture of card B; b is card B and o lists the holes with a star."""
PARAMS = {'b': ('*..', '***', '**.'), 'o': ('ULRD', 'LR', 'LRD', '', 'RD')}
ANSWER = 3
VARIANTS = [{'b': ('*..', '***', '*.*'), 'o': ('ULRD', 'LR', 'LRD', '', 'RD')}]


def solve(b=('*..', '***', '**.'), o=('ULRD', 'LR', 'LRD', '', 'RD')):
    return o.index(''.join(h for h, (r, c) in {'U': (0, 1), 'L': (1, 0), 'R': (1, 2), 'D': (2, 1)}.items() if b[r][c] == '*')) + 1


def check(b=('*..', '***', '**.'), o=('ULRD', 'LR', 'LRD', '', 'RD')):
    stars = {(r, c) for r in range(3) for c in range(3) if b[r][c] == '*'}
    seen = {{(0, 1): 'U', (1, 0): 'L', (1, 2): 'R', (2, 1): 'D'}[p] for p in stars if (p[0] + p[1]) % 2}
    return [set(w) == seen for w in o].index(True) + 1

