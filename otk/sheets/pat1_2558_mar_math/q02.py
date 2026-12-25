"""ข้อ 2 — ก: if p is true then q and r are both true, and if p is false both conditionals are true. ข: the premise is false only when
p is true, and then the disjunction is true. Both are right.

Each claim is (premise, its truth value, conclusion). ``check`` uses arithmetic modulo 2."""
from itertools import product

IF = ('>', 'p', ('&', 'q', 'r'))
PARAMS = {'claims': ((IF, True, ('=', ('>', 'p', 'q'), ('>', 'p', 'r'))),
                     (IF, False, ('|', ('&', ('>', ('~', 'p'), 'q'), 'r'), ('|', 'p', ('~', 'r')))))}
ANSWER = 'กข'
VARIANTS = [{'claims': ((IF, True, ('|', ('~', 'p'), 'q')), (IF, False, ('|', 'q', 'r')))},
            {'claims': ((('>', 'p', ('|', 'q', 'r')), True, ('=', ('>', 'p', 'q'), ('>', 'p', 'r'))), (IF, False, 'p'))},
            {'claims': ((IF, True, 'q'), (IF, False, ('&', 'p', 'q')))}]


def solve(claims):
    def value(f, e):
        if isinstance(f, str):
            return e[f]
        if f[0] == '~':
            return not value(f[1], e)
        a, b = value(f[1], e), value(f[2], e)
        return {'&': a and b, '|': a or b, '>': (not a) or b, '=': a == b}[f[0]]
    rows = [dict(zip('pqr', t)) for t in product((True, False), repeat=3)]
    return ''.join(n for n, (f, t, g) in zip('กข', claims) if all(value(g, e) for e in rows if value(f, e) == t)) or 'ไม่มี'


def check(claims):
    def bit(f, e):
        if isinstance(f, str):
            return e['pqr'.index(f)]
        a = bit(f[1], e)
        if f[0] == '~':
            return (1 + a) % 2
        b = bit(f[2], e)
        return {'&': a * b, '|': a + b + a * b, '>': 1 + a + a * b, '=': 1 + a + b}[f[0]] % 2
    out = ''
    for name, (f, t, g) in zip('กข', claims):
        broken = sum((bit(f, e) == int(t)) * (1 - bit(g, e)) for e in product((0, 1), repeat=3))
        out += '' if broken else name
    return out or 'ไม่มี'
