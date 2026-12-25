"""ข้อ 4 — f is defined at 0 as well as for |x| ≥ 2, but g is not, so f ≠ g: choice 1 is wrong.

``k`` is the 4 in x⁴ − 4x² and x² − 4. The answer lists the wrong choices. ``check`` compares f and g on a grid."""
import math
from fractions import Fraction

PARAMS = {'k': 4}
ANSWER = (1,)
VARIANTS = [{'k': 9}, {'k': 0}, {'k': 1}]


def solve(k):
    out = [1] if k > 0 else []
    if k > 4:
        out += [2, 3]
    return tuple(out)


def check(k):
    def root(v):
        return None if v < 0 else math.sqrt(v)
    f = lambda x: root(x ** 4 - k * x * x)
    g = lambda x: None if x * x < k else abs(x) * root(x * x - k)
    X = [Fraction(j, 8) for j in range(-80, 81)]
    near = lambda p, q: p == q if p is None or q is None else abs(p - q) < 1e-9
    values = [round(f(x), 9) for x in X if f(x) is not None]
    good = (all(near(f(x), g(x)) for x in X), all(f(x) is not None for x in X if x <= -2),
            all(f(x) is not None for x in X if x >= 2), len(set(values)) < len(values))
    return tuple(i for i, v in enumerate(good, 1) if not v)
