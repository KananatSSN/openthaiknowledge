"""ข้อ 6 — ∫_{lo}^{hi} |px − q| dx (p = 2, q = 1, [−2, 0]); the root q/p lies to the right, so it is ∫(q − px) = 6.

``check`` integrates numerically with Gauss–Legendre.
"""


from otk.sheets._shared.calculus import gauss

PARAMS = {"p": 2.0, "q": 1.0, "lo": -2.0, "hi": 0.0}
ANSWER = 6.0
VARIANTS = [{"hi": 2.0}, {"q": 3.0}, {"p": 1.0, "lo": -1.0, "hi": 3.0}]


def _solve(p, q, lo, hi):
    """Split at the root c = q/p (p > 0): q − px on the left, px − q on the right."""
    c = min(max(q / p, lo), hi)

    def left(x):
        return q * x - p * x * x / 2

    return (left(c) - left(lo)) - (left(hi) - left(c))


def solve(p=2.0, q=1.0, lo=-2.0, hi=0.0):
    return _solve(p, q, lo, hi)


def check(p=2.0, q=1.0, lo=-2.0, hi=0.0):
    return gauss(lambda x: abs(p * x - q), lo, max(lo, min(hi, q / p))) + gauss(lambda x: abs(p * x - q), max(lo, min(hi, q / p)), hi)
