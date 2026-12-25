"""ข้อ 14 — the bound makes f′ = 0 everywhere, so f = 8 and h = 8/g; h′/h² = −g′/(gh) = −4/8 = −0.5.

``f`` is the 8 and ``g1`` the 4. ``check`` takes lines for g and finds the slope of h from values."""
from fractions import Fraction

PARAMS = {'f': 8, 'g1': 4}
ANSWER = Fraction(-1, 2)
TOL = 1e-6
VARIANTS = [{'f': 3}, {'g1': -5}, {'f': 10, 'g1': 7}]


def solve(f, g1):
    return Fraction(-g1, f)


def check(f, g1):
    out = []
    for g0 in (1, 2.5, 6):
        h = lambda x: f / (g0 + g1 * (x - 7))
        out.append((h(7 + 1e-5) - h(7 - 1e-5)) / 2e-5 / h(7) ** 2)
    return out[0] if max(out) - min(out) < 1e-6 else None
