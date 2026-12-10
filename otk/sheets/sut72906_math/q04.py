"""ข้อ 4 — ∫₀^u x/(x² + 1)² dx (u = 1) = (1 − 1/(1 + u²))/2 = 1/4.

``check`` integrates numerically with Gauss–Legendre.
"""


from otk.sheets._shared.calculus import gauss

PARAMS = {"u": 1.0}
ANSWER = 0.25
VARIANTS = [{"u": 2.0}, {"u": 0.5}, {"u": 3.0}]


def solve(u=1.0):
    return (1 - 1 / (1 + u * u)) / 2


def check(u=1.0):
    return gauss(lambda x: x / (x * x + 1) ** 2, 0.0, u)
