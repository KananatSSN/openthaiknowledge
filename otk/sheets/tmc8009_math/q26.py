"""ข้อ 26 — BD = (41² + 51² − 58²)/102 = 9 and AD = 40; F is the middle of the hypotenuse AD of AED, so DF = 20 and DF² = 400.

``check`` finds E and F with coordinates; ca is the 58."""
from fractions import Fraction

PARAMS = {'ca': 58}
ANSWER = 400
VARIANTS = [{'ca': 50}]


def solve(ca=58):
    bd = Fraction(41 ** 2 + 51 ** 2 - ca * ca, 102)
    return (41 ** 2 - bd * bd) / 4


def check(ca=58):
    # D(0, 0), C(p, 0), A(0, h): only h² and p are rational, so use y = h·v
    p = Fraction(51 ** 2 + ca * ca - 41 ** 2, 102)
    h2 = ca * ca - p * p
    t = p * p / (p * p + h2)                                # E = A + t'(C − A) with DE ⟂ CA; t is the share from C to A
    ex, ev = p * (1 - t), t
    # F(0, h·f) with (1 − f)²h² = ex² + (ev − f)²h²
    f = (h2 - ex * ex - ev * ev * h2) / (2 * h2 * (1 - ev))
    return f * f * h2

