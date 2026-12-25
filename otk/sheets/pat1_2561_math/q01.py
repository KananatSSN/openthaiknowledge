"""ข้อ 1 — a tautology is true in every row: ∼(p → ∼q) → q is (p ∧ q) → q, so choice 3.

Forms are nested tuples ('~', A), ('&', A, B), ('|', A, B), ('>', A, B). The answer is the list of tautologous
choices. ``solve`` runs the truth table; ``check`` tries to falsify each form by splitting it into cases."""
from itertools import product

_NQ, _NP = ('~', 'q'), ('~', 'p')
PARAMS = {'forms': (('|', _NP, ('&', _NP, 'q')), ('&', ('|', 'q', _NQ), ('>', 'p', _NQ)), ('>', ('~', ('>', 'p', _NQ)), 'q'),
                    ('>', ('|', _NP, 'q'), ('&', _NP, _NQ)), ('>', ('&', _NP, 'q'), ('&', _NQ, 'p')))}
ANSWER = (3,)
VARIANTS = [{'forms': (('|', 'p', _NP), 'p', ('>', 'p', 'q'))},
            {'forms': (('>', ('&', 'p', 'q'), 'p'), ('>', 'p', ('&', 'p', 'q')), ('>', 'p', ('|', 'p', 'q')))},
            {'forms': (('>', ('&', ('>', 'p', 'q'), _NQ), _NP), ('>', ('&', ('>', 'p', 'q'), 'q'), 'p'))}]


def value(f, env):
    if isinstance(f, str):
        return env[f]
    if f[0] == '~':
        return not value(f[1], env)
    a, b = value(f[1], env), value(f[2], env)
    return {'&': a and b, '|': a or b, '>': (not a) or b}[f[0]]


def solve(forms):
    rows = [dict(zip('pq', r)) for r in product((True, False), repeat=2)]
    return tuple(i for i, f in enumerate(forms, 1) if all(value(f, e) for e in rows))


def ways(f, want, env):
    """Every extension of env that gives f the value want."""
    if isinstance(f, str):
        if env.get(f, want) == want:
            yield {**env, f: want}
        return
    if f[0] == '~':
        yield from ways(f[1], not want, env)
        return
    left = not want if f[0] == '>' else want                 # A → B is ∼A ∨ B
    both = want if f[0] == '&' else not want
    if both:
        for e in ways(f[1], left, env):
            yield from ways(f[2], want, e)
    else:
        yield from ways(f[1], left, env)
        yield from ways(f[2], want, env)


def check(forms):
    return tuple(i for i, f in enumerate(forms, 1) if next(ways(f, False, {}), None) is None)
