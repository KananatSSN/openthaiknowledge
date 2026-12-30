"""ข้อ 27 — C cannot be behind A, so C is third and A fourth; then D is first and B second. The answer is the option number.

``check`` tests all orders; opts lists the options."""
from itertools import permutations

PARAMS = {'opts': ('A1', 'B2', 'D4', 'A<B', 'C<D')}
ANSWER = 2
VARIANTS = [{'opts': ('A1', 'D4', 'B2', 'A<B', 'C<D')}]


def solve(opts=('A1', 'B2', 'D4', 'A<B', 'C<D')):
    rank = {'D': 1, 'B': 2, 'C': 3, 'A': 4}
    ok = [rank[o[0]] < rank[o[2]] if '<' in o else rank[o[0]] == int(o[1]) for o in opts]
    return ok.index(True) + 1 if ok.count(True) == 1 else None


def check(opts=('A1', 'B2', 'D4', 'A<B', 'C<D')):
    said = (('A', 'C', (1, 2)), ('B', 'D', (3, 4)), ('C', 'D', (2,)))
    good = []
    for p in permutations((1, 2, 3, 4)):
        r = dict(zip('ABCD', p))
        if all((r[x] in places) == (r[x] > r[who]) for who, x, places in said):
            good.append(r)
    out = [k for k, o in enumerate(opts, 1) if all(r[o[0]] < r[o[2]] if '<' in o else r[o[0]] == int(o[1]) for r in good)]
    return out[0] if len(out) == 1 and good else None

