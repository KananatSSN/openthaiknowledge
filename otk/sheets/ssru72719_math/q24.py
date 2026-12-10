"""ข้อ 10.1 (digest 24) — ∫₁^∞ dx/(x − 1)^p (p = 1/3): integrable at x = 1 (p < 1), but at infinity the integrand behaves like 1/x^p with
p ≤ 1, so the integral diverges. (For p > 1 the end at 1 diverges instead: it diverges for every p.)

The answer is the verdict. ``check`` judges both ends by integral growth (buu73240 ``_verdict``): the far end directly, the end at
1 after x = 1 + 1/u.
"""

from otk.sheets.buu73240_math._verdict import by_growth

PARAMS = {"p": 1 / 3}
ANSWER = "diverges"
VARIANTS = [{"p": 2.0}, {"p": 1.0}, {"p": 0.5}]


def solve(p=1 / 3):
    return "diverges"


def check(p=1 / 3):
    far = by_growth(lambda x: x ** -p)
    near = by_growth(lambda u: u ** (p - 2))             # ∫ (1/u)^{−p} du/u² near u → ∞
    return "converges" if far == near == "converges" else "diverges"
