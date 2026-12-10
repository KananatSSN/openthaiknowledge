"""ข้อ 12 — −1/2, −1/4, −1/8, …: aₙ = −rⁿ (r = 1/2) → 0 since |r| < 1: ลู่เข้า สู่ 0.

The answer is ("converges", 0). ``check`` evaluates a₂₀₀.
"""

PARAMS = {"r": 0.5}
ANSWER = ("converges", 0.0)
VARIANTS = [{"r": 0.9}, {"r": -0.5}, {"r": 0.1}]
TOL = 1e-9


def solve(r=0.5):
    return ("converges", 0.0) if abs(r) < 1 else ("diverges", None)


def check(r=0.5):
    a = -(r ** 200)
    return ("converges", a) if abs(a) < 1e-9 else ("diverges", None)
