"""ข้อ 27 — the external tangent AB and the internal tangent CD cross between the circles at an angle θ: the C₁ side sees θ, so
∠EO₁G = 180° − θ, and the C₂ side sees 180° − θ, so ∠FO₂H = θ. With EI a diameter, ∠EIG = ∠EO₁G/2. Then
180° − 2∠EIG = 3∠EIG gives ∠EIG = 36°.

The answer is ∠EIG. ``k`` is the multiple (3). ``solve`` solves 180 − 2φ = kφ; ``check`` builds the circles' tangent angles from θ and
bisects on θ."""

PARAMS = {'k': 3}
ANSWER = 36.0
VARIANTS = [{'k': 2}, {'k': 4}, {'k': 7}]
TOL = 1e-9


def solve(k=3):
    return 180 / (k + 2)


def check(k=3):
    def gap(theta):
        eo1g = 180 - theta            # the quadrilateral P E O1 G has right angles at E and G
        fo2h = theta
        eig = eo1g / 2
        return fo2h - k * eig

    lo, hi = 0.0, 180.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if gap(m) < 0 else (lo, m)
    return (180 - lo) / 2
