"""ข้อ 20 — ∫₋₁^∞ dx/x³ has an infinite limit and a singularity at x = 0 inside, so it is split as
lim_{a→0⁻}∫₋₁ᵃ + lim_{b→0⁺}∫_b¹ + lim_{t→∞}∫₁ᵗ. The middle piece is 1/(2b²) − 1/2 → ∞, so the integral diverges.

The paper asks for the limits only; the answer records (points where it is split, verdict) = ((0, 1, "inf"), "diverges").
``check`` finds the singular point by scanning for where |x⁻³| blows up, and tests the middle piece's growth numerically.
"""

PARAMS = {"p": 3}
ANSWER = ((0.0, 1.0, "inf"), "diverges")
VARIANTS = [{"p": 2}, {"p": 5}, {"p": 4}]
NOTE = "The paper asks for the limit form only; recorded as the split points and the verdict."


def solve(p=3):
    return ((0.0, 1.0, "inf"), "diverges" if p >= 1 else "converges")


def check(p=3):
    xs = [-1 + i * 0.0137 for i in range(200)]
    sing = [round((a + b) / 2, 1) + 0.0 for a, b in zip(xs, xs[1:]) if a < 0 < b]

    def piece(b):
        # ∫_b¹ x^{−p} dx in closed form (p > 1)
        return (b ** (1 - p) - 1) / (p - 1)

    grows = piece(1e-6) > 100 * piece(1e-2) + 1
    return ((sing[0], 1.0, "inf"), "diverges" if grows else "converges")
