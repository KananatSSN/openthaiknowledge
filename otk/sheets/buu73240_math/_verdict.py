"""Convergence evidence for the checks: a series Σaₙ with aₙ ↛ 0 diverges; otherwise it is judged by how the integral of |a(x)|
grows over [10³, 10⁶] and [10⁶, 10¹²] (buu73246 ``_conv.integral_growth``): each step squares x, so a convergent tail
shrinks from one step to the next while a divergent one (Σ1/n, Σ1/(n ln n)) does not.
"""

from otk.sheets.buu73246_math._conv import integral_growth


def by_growth(f):
    first, second = integral_growth(f)
    return "converges" if second < 0.9 * first else "diverges"


def series(term, f=None, far=10 ** 9):
    if abs(term(far)) > 1e-6:
        return "diverges"
    return by_growth(f or term)
