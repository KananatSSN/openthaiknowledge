"""ข้อ 16 — sum-to-product: the two sums are 2 sin(σ)cos(δ) and 2 cos(σ)cos(δ) with σ = (α + β)/2, so
tan σ = (−2/3)/(2/√3) = −1/√3 and σ = −π/6 in [−π, 0]: α + β = −π/3 (the printed key).

Note: the printed data cannot be met with both angles in [−π, 0]. cos δ = 2/3 makes the angles σ ± arccos(2/3) ≈ 0.318
and −1.365, and one of them is positive. The key, and this solver, follow the intended half-angle method; ``check``
solves for α and β numerically with no domain restriction and reduces α + β into [−2π, 0].

``S`` = sin α + sin β, ``C`` = cos α + cos β; the answer is α + β in radians."""
import math

PARAMS = {'S': -2 / 3, 'C': 2 / math.sqrt(3)}
ANSWER = -math.pi / 3
TOL = 1e-7
VARIANTS = [{'S': -1, 'C': 1}, {'S': -0.5, 'C': 0.5}, {'S': -1.2, 'C': 0.4}]


def solve(S=-2 / 3, C=2 / math.sqrt(3)):
    sigma = math.atan2(S, C)                 # the branch with cos δ > 0
    if sigma > 0:
        sigma -= math.pi
    if math.hypot(S, C) > 2:
        return None
    return 2 * sigma


def check(S=-2 / 3, C=2 / math.sqrt(3)):
    # minimise the squared residual over a grid, then refine by Newton's method on the two equations
    best = min(((math.sin(a) + math.sin(b) - S) ** 2 + (math.cos(a) + math.cos(b) - C) ** 2, a, b)
               for a in [k * math.pi / 180 for k in range(-180, 181)]
               for b in [k * math.pi / 180 for k in range(-180, 181)])
    _, a, b = best
    for _ in range(50):
        f1, f2 = math.sin(a) + math.sin(b) - S, math.cos(a) + math.cos(b) - C
        J = ((math.cos(a), math.cos(b)), (-math.sin(a), -math.sin(b)))
        det = J[0][0] * J[1][1] - J[0][1] * J[1][0]
        a -= (f1 * J[1][1] - f2 * J[0][1]) / det
        b -= (J[0][0] * f2 - J[1][0] * f1) / det
    total = a + b
    while total > 0:
        total -= 2 * math.pi
    while total < -2 * math.pi:
        total += 2 * math.pi
    return total
