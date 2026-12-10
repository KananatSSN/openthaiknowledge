"""ข้อ 4–5 — ∫₀^u x/(k + x²)² dx (k = 4) = (1/k − 1/(k + u²))/2; ข้อ 4 (u = 1): 1/40.

``check`` integrates numerically with Gauss–Legendre.
"""


from otk.sheets._shared.calculus import gauss

PARAMS = {"k": 4.0, "u": 1.0}
ANSWER = 1 / 40
VARIANTS = [{"u": 2.0}, {"k": 1.0}, {"k": 9.0, "u": 3.0}]


def solve(k=4.0, u=1.0):
    return (1 / k - 1 / (k + u * u)) / 2


def check(k=4.0, u=1.0):
    return gauss(lambda x: x / (k + x * x) ** 2, 0.0, u)
