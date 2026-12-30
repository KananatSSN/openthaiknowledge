"""ข้อ 2 — The more blocks, the less water. The answer is the option number.

``check`` takes the blocks out of equal levels; b lists the blocks in A, B and C."""
PARAMS = {'b': (4, 2, 3), 'o': ('ABC', 'BAC', 'BCA', 'ACB', 'CBA')}
ANSWER = 4
VARIANTS = [{'b': (4, 3, 2), 'o': ('ABC', 'BAC', 'BCA', 'ACB', 'CBA')}, {'b': (2, 3, 4), 'o': ('ABC', 'BAC', 'BCA', 'ACB', 'CBA')}]


def solve(b=(4, 2, 3), o=('ABC', 'BAC', 'BCA', 'ACB', 'CBA')):
    return o.index(''.join(sorted('ABC', key=lambda g: -b['ABC'.index(g)]))) + 1


def check(b=(4, 2, 3), o=('ABC', 'BAC', 'BCA', 'ACB', 'CBA')):
    level = {g: 100 - k for g, k in zip('ABC', b)}
    return next(k for k, w in enumerate(o, 1) if level[w[0]] < level[w[1]] < level[w[2]])

