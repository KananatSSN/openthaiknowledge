"""ข้อ 1 — ก is a tautology (both sides are p ∨ q); ข is not (try p, q true); in ค the left side is always true but p → r
is not. ก and ข are right.

Each claim is (form, True for "a tautology" or False for "not one"); ค is the equivalence written with '='. ``check`` uses
arithmetic modulo 2."""
from itertools import product

PARAMS = {'claims': ((('>', ('>', ('~', 'p'), 'q'), ('>', ('~', 'q'), 'p')), True),
                     (('=', ('>', 'p', 'q'), ('&', ('~', 'p'), 'q')), False),
                     (('=', ('|', ('>', 'p', 'q'), ('>', ('~', 'r'), ('~', 'q'))), ('>', 'p', 'r')), True))}
ANSWER = 'กข'
VARIANTS = [{'claims': ((('>', 'p', ('|', 'p', 'r')), True), (('=', ('>', 'p', 'q'), ('|', ('~', 'p'), 'q')), False), (('>', ('&', 'p', 'q'), 'r'), False))},
            {'claims': ((('=', 'p', 'q'), True), (('&', 'p', ('~', 'p')), False), (('=', ('>', 'p', 'q'), ('>', ('~', 'q'), ('~', 'p'))), True))},
            {'claims': ((('>', ('&', ('>', 'p', 'q'), ('>', 'q', 'r')), ('>', 'p', 'r')), True), (('>', 'p', 'p'), False), (('=', ('|', 'p', 'q'), 'r'), True))}]


def solve(claims):
    def value(f, e):
        if isinstance(f, str):
            return e[f]
        if f[0] == '~':
            return not value(f[1], e)
        a, b = value(f[1], e), value(f[2], e)
        return {'&': a and b, '|': a or b, '>': (not a) or b, '=': a == b}[f[0]]
    rows = [dict(zip('pqr', t)) for t in product((True, False), repeat=3)]
    return ''.join(n for n, (f, want) in zip('กขค', claims) if all(value(f, e) for e in rows) == want) or 'ไม่มี'


def check(claims):
    def bit(f, e):
        if isinstance(f, str):
            return e['pqr'.index(f)]
        a = bit(f[1], e)
        if f[0] == '~':
            return (1 + a) % 2
        b = bit(f[2], e)
        return {'&': a * b, '|': a + b + a * b, '>': 1 + a + a * b, '=': 1 + a + b}[f[0]] % 2
    return ''.join(n for n, (f, want) in zip('กขค', claims)
                   if (sum(bit(f, e) for e in product((0, 1), repeat=3)) == 8) == want) or 'ไม่มี'
