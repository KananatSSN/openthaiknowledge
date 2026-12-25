"""ข้อ 19 — d = 0, 16b/3 = −64/3 gives b = −4 and f(1) = 0 gives c = 0. g = x⁴ − 4x³/3, and g″ = g′ + g becomes
3x⁴ + 8x³ − 48x² + 24x = 0.

The integral is ``total``. The answer is the coefficients of 3(g + g′ − g″) from x⁴ down to the constant. ``check`` finds b from
trial integrals and works with coefficient lists."""
from fractions import Fraction

PARAMS = {'total': Fraction(-64, 3)}
ANSWER = (3, 8, -48, 24, 0)
VARIANTS = [{'total': 0}, {'total': 16}, {'total': -32}]


def solve(total):
    b = Fraction(3 * total, 16)
    c = -4 - b
    return 3, 12 + b, 3 * (c / 2 + b - 12), 3 * (c - 2 * b), -3 * c


def check(total):
    f = lambda b: [Fraction(0), -4 - b, b, Fraction(4)]  # constant first; f(0) = f(1) = 0
    whole = lambda p: sum(v * (2 ** (i + 1) - (-2) ** (i + 1)) / (i + 1) for i, v in enumerate(p))
    zero, one = whole(f(Fraction(0))), whole(f(Fraction(1)))
    p = f((total - zero) / (one - zero))
    g = [Fraction(0)] + [v / (i + 1) for i, v in enumerate(p)]
    second = [i * v for i, v in enumerate(p)][1:]
    out = [g[i] + (p[i] if i < 4 else 0) - (second[i] if i < 3 else 0) for i in range(5)]
    return tuple(3 * v for v in reversed(out))
