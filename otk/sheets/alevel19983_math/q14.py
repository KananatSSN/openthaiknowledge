"""ข้อ 14 — The sum is cos(2θ − θ)/(sin θ cos θ) = 1/sin θ = cosec θ.

``m`` multiplies θ; ``swap`` changes the expression to sin 2θ/sin θ − cos 2θ/cos θ, which is sec θ.
``check`` compares values."""
import math

PARAMS = {'m': 1, 'swap': False}
ANSWER = 'cosec θ'
VARIANTS = [{'m': 2}, {'swap': True}, {'m': 3, 'swap': True}]


def solve(m=1, swap=False):
    return ('sec ' if swap else 'cosec ') + ('' if m == 1 else str(m)) + 'θ'


def check(m=1, swap=False):
    named = {'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
             'cosec': lambda t: 1 / math.sin(t), 'sec': lambda t: 1 / math.cos(t)}

    def expr(t):
        a = m * t
        if swap:
            return math.sin(2 * a) / math.sin(a) - math.cos(2 * a) / math.cos(a)
        return math.cos(2 * a) / math.sin(a) + math.sin(2 * a) / math.cos(a)
    fits = [(f, k) for f in named for k in range(1, 7)
            if all(math.isclose(expr(t), named[f](k * t)) for t in (0.17, 0.4, 1.1))]
    assert len(fits) == 1
    f, k = fits[0]
    return f'{f} ' + ('' if k == 1 else str(k)) + 'θ'
