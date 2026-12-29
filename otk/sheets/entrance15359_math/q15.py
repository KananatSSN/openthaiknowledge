"""ข้อ 15 — (ก) is the definition of f′(x) by two equal one-sided limits; (ข) is false: the slope of 1/f is −f′(a)/f(a)².

``slope`` is the formula claimed in (ข). The answer lists the true statements. ``check`` measures slopes on f(x) = eˣ + 1
and f(x) = x² + 2."""
from math import exp

PARAMS = {'slope': 'upside down'}
ANSWER = 'ก'
VARIANTS = [{'slope': 'quotient rule'}]


def solve(slope='upside down'):
    return 'ก, ข' if slope == 'quotient rule' else 'ก'


def check(slope='upside down'):
    claimed = {'upside down': lambda f, d: 1 / d, 'quotient rule': lambda f, d: -d / f ** 2}[slope]
    h, first, second = 1e-5, True, True
    for f in (lambda x: exp(x) + 1, lambda x: x * x + 2):
        for a in (0.5, 1.3):
            right, left = (f(a + h) - f(a)) / h, (f(a - h) - f(a)) / -h
            d = (right + left) / 2
            first = first and abs(right - left) < 1e-3
            measured = (1 / f(a + h) - 1 / f(a - h)) / (2 * h)
            second = second and abs(claimed(f(a), d) - measured) < 1e-6
    return ', '.join(n for n, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'
