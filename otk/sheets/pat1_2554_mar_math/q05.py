"""ข้อ 5 — f(x) = (1 − x)/(1 + x) for x ≠ −1. Its graph is symmetric about (−1, −1), which is choice 4. The stem does not fix f(−1); choice 4 needs
f(−1) = −1.

``v`` is f(−1) and ``s`` the sign in choice 1. The answer lists the true choices. ``check`` tests many fractions."""
from fractions import Fraction

PARAMS = {'v': -1, 's': -1}
ANSWER = (4,)
VARIANTS = [{'s': 1}, {'v': 0}, {'v': 0, 's': 1}]


def solve(v, s):
    # f(f(x)) = x away from −1, and f(v) = −1 only for v = −1
    return tuple(i for i, r in enumerate((s == 1 and v == -1, False, False, 2 * v == -2), 1) if r)


def check(v, s):
    f = lambda x: v if x == -1 else (1 - x) / (1 + x)
    X = [Fraction(k, 6) for k in range(-40, 41)]
    right = (all(f(f(x)) == s * x for x in X), all(f(-x) == f((1 + x) / (1 - x)) for x in X if x != 1),
             all(f(1 / x) == f(x) for x in X if x), all(f(-2 - x) == -2 - f(x) for x in X))
    return tuple(i for i, r in enumerate(right, 1) if r)
