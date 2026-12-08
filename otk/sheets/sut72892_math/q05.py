"""ข้อ 5 — ∫₀² x/(4 + x²)² dx = (1/4 − 1/8)/2 = 1/16 (ข้อ 4's family).

``check`` integrates numerically with Gauss–Legendre.
"""


from otk.sheets._shared.calculus import gauss

PARAMS = {"k": 4.0, "u": 2.0}
ANSWER = 1 / 16
VARIANTS = [{"u": 1.0}, {"k": 1.0}, {"k": 9.0, "u": 3.0}]


def solve(k=4.0, u=2.0):
    return (1 / k - 1 / (k + u * u)) / 2


def check(k=4.0, u=2.0):
    return gauss(lambda x: x / (k + x * x) ** 2, 0.0, u)
