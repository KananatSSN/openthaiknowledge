"""ข้อ 17 — continuity at b gives a = 0, then at a gives b = 4: f is x, x² + 4x, 8x. f(f(−4)) = −4 (ก);
f(4) = 32 = f(0) + f(4) (ข); f′(f(2)) = f′(12) = 8 but f(f′(2)) = f(8) = 64 (ค is wrong).

4 is ``s`` (> 0) and the 2 in ค is ``t``. ``check`` searches a and b in quarters and differentiates numerically."""
from fractions import Fraction

PARAMS = {'s': 4, 't': 2}
ANSWER = 'กข'
VARIANTS = [{'t': -1}, {'s': Fraction(1, 2), 't': 1}, {'s': 3, 't': 5}]


def solve(s, t):
    f = lambda x: x if x <= 0 else x * x + s * x if x <= s else 2 * s * x
    d = lambda x: 1 if x <= 0 else 2 * x + s if x <= s else 2 * s
    return 'กข' + ('ค' if d(f(t)) == f(d(t)) else '')


def check(s, t):
    pairs = [(Fraction(i, 4), Fraction(j, 4)) for i in range(-24, 25) for j in range(i + 1, 33)]
    fits = [(a, b) for a, b in pairs
            if a + b - s == a * a + b * a + a and b * b + b * b + a == 2 * b * b - a]
    assert len(fits) == 1
    a, b = fits[0]
    f = lambda x: x + b - s if x <= a else x * x + b * x + a if x <= b else 2 * b * x - a
    h = Fraction(1, 10 ** 6)
    d = lambda x: (f(x + h) - f(x - h)) / (2 * h)        # exact for the pieces used
    out = (f(f(a - b)) == a - b, f(a + b) == f(a) + f(b), d(f(t)) == f(d(t)))
    return ''.join(n for n, v in zip('กขค', out) if v)
