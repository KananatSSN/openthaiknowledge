"""ข้อ 7 — g(x) ≥ 1, so f(g(x)) = 3 (ก); fg = (x + 1)/√(1 − x²), not g + 1 (ข); f/g = (x + 1)√(1 − x²) (ค). ก and ค are right.

f(x) = x + s below ``cut`` and 3 from there on; ``value`` is the 3 claimed in ก. ``check`` samples (−1, 1)."""
import math

PARAMS = {'s': 1, 'cut': 1, 'value': 3}
ANSWER = 'กค'
VARIANTS = [{'cut': 2}, {'s': 2}, {'value': 4}, {'s': 2, 'cut': 2}]


def solve(s, cut, value):
    return ('ก' if cut <= 1 and value == 3 else '') + ('ค' if s == 1 else '') or 'ไม่มี'      # ข never holds: s + x ≠ 1 + √…


def check(s, cut, value):
    f = lambda x: 3 if x >= cut else x + s
    g = lambda x: 1 / math.sqrt(1 - x * x)
    xs = [k / 50 for k in range(-49, 50)]
    near = lambda a, b: abs(a - b) < 1e-9
    a = all(near(f(g(x)), value) for x in xs)
    b = all(near(f(x) * g(x), g(x) + 1) for x in xs)
    c = all(near(f(x) / g(x), (x + 1) * math.sqrt(1 - x * x)) for x in xs)
    return ''.join(n for n, t in zip('กขค', (a, b, c)) if t) or 'ไม่มี'
