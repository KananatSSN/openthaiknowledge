"""ข้อ 18 — g(n) = 2^(1 − 1/2ⁿ) rises towards 2, and f ∘ g leaves out g(0) = 1.

``check`` follows the exponents of 2 as fractions."""
from fractions import Fraction as F

PARAMS = {'e': 0}                               # g(0) = 2ᵉ
ANSWER = '3'
VARIANTS = [{'e': 1}]


def solve(e=0):
    return '3' if e < 1 else '1, 2, 4'          # e = 1 keeps g at 2


def check(e=0):
    g = [F(e)]
    for _ in range(40):
        g.append((1 + g[-1]) / 2)               # √(2·2ˣ)
    a, b = g[:-1], g[1:]
    t = (len(set(a)) == len(a), len(set(b)) == len(b), g[0] in b, all(x < 1 for x in g))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v)
