"""ข้อ 1 — 2⁶⁷ < 5³⁰ is true and 2⁶⁹ > 5³¹ is false, so (Q ↔ ∼P) → Q is false; only choice 3 is also false.

Forms are nested tuples with '~', '&', '|', '>', '='. The answer lists the choices whose value equals that of
``given``. ``solve`` compares whole powers; ``check`` compares logarithms and evaluates the forms modulo 2."""
import math

_NP, _NQ = ('~', 'P'), ('~', 'Q')
PARAMS = {'p': (67, 30), 'q': (69, 31), 'given': ('>', ('=', 'Q', _NP), 'Q'),
          'forms': (('>', ('&', 'Q', 'P'), 'P'), ('>', ('=', 'P', 'Q'), ('&', 'P', 'Q')), ('>', ('>', _NQ, 'P'), 'Q'),
                    ('&', ('=', 'P', _NQ), 'P'), ('=', 'P', ('&', _NQ, 'P')))}
ANSWER = (3,)
VARIANTS = [{'p': (70, 30)}, {'q': (73, 31)}, {'p': (70, 30), 'q': (73, 31)}, {'given': ('=', 'P', 'Q')}]


def solve(p, q, given, forms):
    env = {'P': 2 ** p[0] < 5 ** p[1], 'Q': 2 ** q[0] > 5 ** q[1]}

    def value(f):
        if isinstance(f, str):
            return env[f]
        if f[0] == '~':
            return not value(f[1])
        a, b = value(f[1]), value(f[2])
        return {'&': a and b, '|': a or b, '>': (not a) or b, '=': a == b}[f[0]]
    return tuple(i for i, f in enumerate(forms, 1) if value(f) == value(given))


def check(p, q, given, forms):
    lg = math.log2(5)
    env = {'P': int(p[0] < p[1] * lg), 'Q': int(q[0] > q[1] * lg)}

    def bit(f):
        if isinstance(f, str):
            return env[f]
        a = bit(f[1])
        if f[0] == '~':
            return (1 + a) % 2
        b = bit(f[2])
        return {'&': a * b, '|': a + b + a * b, '>': 1 + a + a * b, '=': 1 + a + b}[f[0]] % 2
    return tuple(i for i, f in enumerate(forms, 1) if bit(f) == bit(given))
