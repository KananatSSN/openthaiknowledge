"""ข้อ 163 — (sin x − cos x)[ab(sin x + cos x) + a² + b²] = 0, and the bracket is at least (2 − √2)ab > 0: A = B, so A − B = ∅.

``check`` finds the solutions in one turn by sign changes; step is the multiple of π in the definition of B."""
from math import cos, pi, sin

PARAMS = {'step': 1}
ANSWER = '∅'
VARIANTS = [{'step': 2}]


def solve(step=1):
    # A = {π/4 + kπ}; with steps of 2π, B misses every second solution
    return '∅' if step == 1 else '{5π/4 + 2kπ}'


def check(step=1):
    n, left = 4001, set()
    for a, b in ((2, 3), (0.5, 0.4), (7, 1)):
        def f(x):
            s, c = sin(x), cos(x)
            return (a * s + b) * (b * s + a) - (a * c + b) * (b * c + a)
        xs = [2 * pi * k / n for k in range(n + 1)]
        for lo, hi in zip(xs, xs[1:]):
            if f(lo) * f(hi) < 0:
                quarter = round((lo + hi) / 2 / (pi / 4), 2)
                if (quarter - 1) % (4 * step):
                    left.add(f'{quarter:g}')
    return '{' + ', '.join(f'{q}π/4 + 2kπ' for q in sorted(left)) + '}' if left else '∅'
