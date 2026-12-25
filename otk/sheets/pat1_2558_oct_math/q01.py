"""ข้อ 1 — p true would make the two sides differ, so p is false and r = ∼q. Then (p → q) ∨ (r → p) is true, and the other four
statements are wrong: choice 2.

``premise`` is the proposition known to be true. The answer lists the right choices. ``check`` uses arithmetic modulo 2."""
from itertools import product

PARAMS = {'premise': ('=', ('|', 'p', 'r'), ('&', ('~', 'p'), ('~', 'q')))}
ANSWER = (2,)
VARIANTS = [{'premise': ('&', 'p', ('&', 'q', ('~', 'r')))}, {'premise': ('&', 'p', ('&', 'q', 'r'))},
            {'premise': ('&', ('~', 'p'), ('=', 'q', 'r'))}]
CHOICES = ((('|', ('=', 'q', 'r'), 'p'), True), (('|', ('>', 'p', 'q'), ('>', 'r', 'p')), True),
           (('&', ('>', 'r', 'q'), ('&', 'p', 'q')), True), (('|', ('>', 'q', ('~', 'p')), ('&', 'q', 'r')), False),
           (('=', ('|', 'r', 'q'), ('>', 'p', ('~', 'r'))), False))


def solve(premise):
    def value(f, e):
        if isinstance(f, str):
            return e[f]
        if f[0] == '~':
            return not value(f[1], e)
        a, b = value(f[1], e), value(f[2], e)
        return {'&': a and b, '|': a or b, '>': (not a) or b, '=': a == b}[f[0]]
    rows = [e for t in product((True, False), repeat=3) for e in [dict(zip('pqr', t))] if value(premise, e)]
    return tuple(i for i, (f, want) in enumerate(CHOICES, 1) if all(value(f, e) == want for e in rows))


def check(premise):
    def bit(f, e):
        if isinstance(f, str):
            return e['pqr'.index(f)]
        a = bit(f[1], e)
        if f[0] == '~':
            return (1 + a) % 2
        b = bit(f[2], e)
        return {'&': a * b, '|': a + b + a * b, '>': 1 + a + a * b, '=': 1 + a + b}[f[0]] % 2
    out = []
    for i, (f, want) in enumerate(CHOICES, 1):
        if not sum(bit(premise, e) * (bit(f, e) != int(want)) for e in product((0, 1), repeat=3)):
            out.append(i)
    return tuple(out)
