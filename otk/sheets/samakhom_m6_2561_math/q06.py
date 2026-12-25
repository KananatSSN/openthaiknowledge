"""ข้อ 6 — h is onto from h∘g∘f, g is onto from g∘f∘h and one-to-one from f∘h∘g; then h is one-to-one, and so f is both too. All three.

The key prints ง (none), which is wrong. ``given`` holds (composite, property). The answer lists f, g and h by number. ``solve`` applies the
rules of composites until nothing is new; ``check`` tries maps of the whole numbers."""
from itertools import product

PARAMS = {'given': (('hgf', 'onto'), ('gfh', 'onto'), ('fhg', 'one'))}
ANSWER = (1, 2, 3)
VARIANTS = [{'given': (('hgf', 'onto'), ('hgf', 'one'))}, {'given': (('hgf', 'onto'), ('hgf', 'one'), ('gfh', 'onto'), ('gfh', 'one'))},
            {'given': (('hgf', 'onto'), ('gfh', 'onto'), ('fhg', 'onto'))}]


def solve(given):
    known = set(given)
    words = {w for name in ('hgf', 'gfh', 'fhg') for w in (name, name[:2], name[1:], name[0], name[1], name[2])}
    while True:
        new = set()
        for w in words:
            for k in range(1, len(w)):
                u, v = w[:k], w[k:]                       # v works first
                onto, one = lambda x: (x, 'onto') in known, lambda x: (x, 'one') in known
                if onto(w):
                    new.add((u, 'onto'))
                    if one(u):
                        new.add((v, 'onto'))
                if one(w):
                    new.add((v, 'one'))
                    if onto(v):
                        new.add((u, 'one'))
                if onto(u) and onto(v):
                    new.add((w, 'onto'))
                if one(u) and one(v):
                    new.add((w, 'one'))
        if new <= known:
            return tuple(i for i, w in enumerate('fgh', 1) if (w, 'onto') in known and (w, 'one') in known)
        known |= new


def check(given):
    maps = (lambda n: n, lambda n: 2 * n, lambda n: n // 2, lambda n: n + 1, lambda n: max(n - 1, 0), lambda n: n ^ 1)
    onto = lambda F: set(range(20)) <= {F(n) for n in range(200)}
    one = lambda F: len({F(n) for n in range(60)}) == 60
    good = [True] * 3
    for f, g, h in product(maps, repeat=3):
        by = {'f': f, 'g': g, 'h': h}

        def word(w):
            return lambda n: by[w[0]](by[w[1]](by[w[2]](n)))
        if all((onto if kind == 'onto' else one)(word(w)) for w, kind in given):
            for i, F in enumerate((f, g, h)):
                good[i] &= onto(F) and one(F)
    return tuple(i for i, v in enumerate(good, 1) if v)
