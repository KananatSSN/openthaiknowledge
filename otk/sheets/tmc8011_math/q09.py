"""ข้อ 9 — g commutes with the cycle f, so g(t) = f(g(i)) = c, g(m) = i, g(c) = t.

``check`` tries all functions g; start is g(i)."""
from itertools import product

PARAMS = {'start': 'm'}
ANSWER = '(i, m), (t, c), (m, i), (c, t)'
VARIANTS = [{'start': 'c'}]


def solve(start='m'):
    ring = 'itmc'
    s = ring.index(start)
    return ', '.join(f'({x}, {ring[(k + s) % 4]})' for k, x in enumerate(ring))


def check(start='m'):
    f = {'i': 't', 't': 'm', 'm': 'c', 'c': 'i'}
    found = [g for g in (dict(zip('itmc', v)) for v in product('itmc', repeat=4)) if g['i'] == start and all(f[g[x]] == g[f[x]] for x in f)]
    assert len(found) == 1
    return ', '.join(f'({x}, {y})' for x, y in found[0].items())
