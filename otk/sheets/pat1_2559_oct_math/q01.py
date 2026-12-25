"""ข้อ 1 — ก is a tautology; ข fails at p true, q false, so it is not one; with p, q both true the form in ค is true, not
false. ก and ข are right.

Each claim is (given or None, form, kind): 'all' means true in every allowed row, 'none' false in every allowed row,
'not' not a tautology. ``check`` uses arithmetic modulo 2."""
from itertools import product

PARAMS = {'claims': ((None, ('>', 'p', ('>', ('>', 'p', 'q'), 'q')), 'all'),
                     (None, ('=', 'p', ('>', ('&', 'p', ('>', 'q', 'p')), 'q')), 'not'),
                     (('&', ('>', 'p', 'q'), ('>', 'q', 'p')), ('>', ('>', 'p', ('>', 'p', 'q')), ('&', 'p', 'q')), 'none'))}
ANSWER = 'กข'
VARIANTS = [{'claims': ((None, ('>', 'p', 'q'), 'all'), (None, ('>', ('&', 'p', 'q'), 'p'), 'not'), (('~', 'p'), ('&', 'p', 'q'), 'none'))},
            {'claims': ((None, ('|', 'p', ('~', 'p')), 'all'), (None, ('=', 'p', 'q'), 'not'), ('p', ('>', 'q', 'p'), 'none'))},
            {'claims': (('q', ('>', 'p', 'q'), 'all'), (None, ('=', ('~', ('~', 'p')), 'p'), 'not'), (('&', 'p', ('~', 'q')), ('>', 'p', 'q'), 'none'))}]


def solve(claims):
    def value(f, e):
        if isinstance(f, str):
            return e[f]
        if f[0] == '~':
            return not value(f[1], e)
        a, b = value(f[1], e), value(f[2], e)
        return {'&': a and b, '|': a or b, '>': (not a) or b, '=': a == b}[f[0]]
    out = ''
    for name, (given, form, kind) in zip('กขค', claims):
        rows = [dict(zip('pq', t)) for t in product((True, False), repeat=2)]
        vals = [value(form, e) for e in rows if given is None or value(given, e)]
        out += name if {'all': all(vals), 'none': not any(vals), 'not': not all(vals)}[kind] else ''
    return out or 'ไม่มี'


def check(claims):
    def bit(f, p, q):
        if isinstance(f, str):
            return p if f == 'p' else q
        a = bit(f[1], p, q)
        if f[0] == '~':
            return (1 + a) % 2
        b = bit(f[2], p, q)
        return {'&': a * b, '|': a + b + a * b, '>': 1 + a + a * b, '=': 1 + a + b}[f[0]] % 2
    out = ''
    for name, (given, form, kind) in zip('กขค', claims):
        weight = [(1 if given is None else bit(given, p, q), bit(form, p, q)) for p in (0, 1) for q in (0, 1)]
        true, false = sum(w * v for w, v in weight), sum(w * (1 - v) for w, v in weight)
        out += name if (false == 0 if kind == 'all' else true == 0 if kind == 'none' else false > 0) else ''
    return out or 'ไม่มี'
