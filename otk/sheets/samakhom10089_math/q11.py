"""ข้อ 11 — The equation is (sin x + cos x)(√3 cos x − sin x − 1) = 0: A = {π/6, 3π/4, 3π/2, 7π/4}, nothing in (π, 3π/2).

``check`` scans each open quarter for sign changes; q is the coefficient of the last two terms."""
from math import cos, pi, sin, sqrt

PARAMS = {'q': 1}
ANSWER = 'A ∩ (π, 3π/2) = ∅'
VARIANTS = [{'q': 0}]
QUARTERS = ('(0, π/2)', '(π/2, π)', '(π, 3π/2)', '(3π/2, 2π)')


def solve(q=1):
    # √3 cos x − sin x = q is cos(x + π/6) = q/2; in units of π/12
    roots = [9, 21] + ([2, 18] if q == 1 else [4, 16])
    empty = [name for k, name in enumerate(QUARTERS) if not any(6 * k < r < 6 * k + 6 for r in roots)]
    return ', '.join(f'A ∩ {name} = ∅' for name in empty)


def check(q=1):
    def f(x):
        s, c = sin(x), cos(x)
        return sqrt(3) * c * c - s * s + (sqrt(3) - 1) * s * c - q * (s + c)
    empty = []
    for k, name in enumerate(QUARTERS):
        xs = [k * pi / 2 + pi / 2 * (i + 0.5) / 1001 for i in range(1001)]
        if not any(f(a) * f(b) <= 0 for a, b in zip(xs, xs[1:])):
            empty.append(name)
    return ', '.join(f'A ∩ {name} = ∅' for name in empty)
