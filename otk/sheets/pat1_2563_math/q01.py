"""ข้อ 1 — ∼P ∧ (P → Q) is true exactly when P is false. Then P → ∼Q is true, so ก (claimed false) is wrong; ข and ค are right.

Forms are nested tuples with '~', '&', '>', '='. ``claims`` pairs each form with the value stated for it; a statement is
right when it holds for every P, Q allowed by ``given``. ``check`` splits ``given`` into cases instead of listing rows."""
from itertools import product

_NP, _NQ = ('~', 'P'), ('~', 'Q')
PARAMS = {'given': ('&', _NP, ('>', 'P', 'Q')),
          'claims': ((('>', ('>', _NP, 'Q'), ('>', 'P', _NQ)), False), (('=', 'P', ('&', 'Q', _NQ)), True),
                     (('>', ('&', 'P', 'Q'), 'Q'), True))}
ANSWER = 'ขค'
VARIANTS = [{'given': ('&', 'P', 'Q')}, {'given': ('&', 'P', _NQ)}, {'given': ('>', 'P', 'Q')}]


def value(f, env):
    if isinstance(f, str):
        return env[f]
    if f[0] == '~':
        return not value(f[1], env)
    a, b = value(f[1], env), value(f[2], env)
    return {'&': a and b, '>': (not a) or b, '=': a == b}[f[0]]


def solve(given, claims):
    rows = [dict(zip('PQ', r)) for r in product((True, False), repeat=2)]
    return ''.join(n for n, (f, v) in zip('กขค', claims) if all(value(f, e) == v for e in rows if value(given, e)))


def ways(f, want, env):
    """Every extension of env that gives f the value want."""
    if isinstance(f, str):
        if env.get(f, want) == want:
            yield {**env, f: want}
    elif f[0] == '~':
        yield from ways(f[1], not want, env)
    else:
        for a, b in product((True, False), repeat=2):
            if {'&': a and b, '>': (not a) or b, '=': a == b}[f[0]] == want:
                for e in ways(f[1], a, env):
                    yield from ways(f[2], b, e)


def check(given, claims):
    out = ''
    for name, (f, v) in zip('กขค', claims):
        if not any(True for e in ways(given, True, {}) for _ in ways(f, not v, e)):
            out += name
    return out
