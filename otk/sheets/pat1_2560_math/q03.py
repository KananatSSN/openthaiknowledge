"""ข้อ 3 — q is true and p, r are not both true. So p ∨ q is true and p ∧ r is false: choice 2 is false.

Forms are nested tuples with '~', '&', '|', '>', '='. The answer lists the choices false in every row allowed by
``given``. ``check`` counts, modulo 2, the allowed rows and those where the choice is true."""
from itertools import product

PARAMS = {'given': ('&', ('>', 'p', ('>', 'q', ('~', 'r'))), 'q'),
          'forms': (('=', ('&', 'p', 'q'), ('&', 'p', 'r')), ('=', ('|', 'p', 'q'), ('&', 'p', 'r')),
                    ('=', ('>', 'p', 'q'), ('|', 'p', 'r')), ('>', 'q', ('&', ('~', 'p'), 'r')),
                    ('>', ('~', ('&', 'p', 'q')), ('&', 'q', ('~', 'r'))))}
ANSWER = (2,)
VARIANTS = [{'given': ('&', 'p', ('&', 'q', ('~', 'r')))}, {'given': ('&', ('~', 'p'), ('&', 'q', 'r'))},
            {'given': ('&', 'p', ('&', 'q', 'r'))}]


def solve(given, forms):
    def value(f, env):
        if isinstance(f, str):
            return env[f]
        if f[0] == '~':
            return not value(f[1], env)
        a, b = value(f[1], env), value(f[2], env)
        return {'&': a and b, '|': a or b, '>': (not a) or b, '=': a == b}[f[0]]
    rows = [e for t in product((True, False), repeat=3) if value(given, e := dict(zip('pqr', t)))]
    return tuple(i for i, f in enumerate(forms, 1) if not any(value(f, e) for e in rows))


def check(given, forms):
    def bit(f, p, q, r):
        if isinstance(f, str):
            return {'p': p, 'q': q, 'r': r}[f]
        a = bit(f[1], p, q, r)
        if f[0] == '~':
            return (1 + a) % 2
        b = bit(f[2], p, q, r)
        return {'&': a * b, '|': a + b + a * b, '>': 1 + a + a * b, '=': 1 + a + b}[f[0]] % 2
    return tuple(i for i, f in enumerate(forms, 1)
                 if sum(bit(given, p, q, r) * bit(f, p, q, r) for p in (0, 1) for q in (0, 1) for r in (0, 1)) == 0)
