"""ข้อ 16 — f and g undo each other, so f⁻¹ ∘ g = g ∘ g = x/(1 − 2x), not x/(1 + 2x).

``check`` puts numbers in each option."""
from fractions import Fraction as F

PARAMS = {'sign': 1}                            # option 3 as x/(1 + 2·sign·x)
ANSWER = '3'
VARIANTS = [{'sign': -1}]


def solve(sign=1):
    # f = [[1, 0], [1, 1]] and g = [[1, 0], [−1, 1]] as x ↦ (ax + b)/(cx + d): only the lower left entry adds up
    lower = {'1': (0, 0), '2': (0, 0), '3': (-2, 2 * sign), '4': (2, 2)}
    return ', '.join(k for k, (a, b) in lower.items() if a != b) or 'ไม่มี'


def check(sign=1):
    def f(x):
        return x / (1 + x)

    def g(x):
        return x / (1 - x)

    def solve_for(h, y):                        # h⁻¹(y), h(x) = x/(1 + sx)
        s = 1 if h is f else -1
        x = y / (1 - s * y)
        assert h(x) == y
        return x
    xs = [F(k, 7) for k in (-20, -9, -2, 3, 10, 25)]
    bad = []
    if any(f(g(x)) != x for x in xs):
        bad.append('1')
    if any(solve_for(f, solve_for(g, x)) != x for x in xs):
        bad.append('2')
    if any(solve_for(f, g(x)) != x / (1 + 2 * sign * x) for x in xs):
        bad.append('3')
    if any(solve_for(g, f(x)) != x / (1 + 2 * x) for x in xs):
        bad.append('4')
    return ', '.join(bad) or 'ไม่มี'
