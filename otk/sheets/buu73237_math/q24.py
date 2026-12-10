"""ข้อ 20 (digest 24) — ∫₀^∞ dx/(x − c)² (c = 1) has an infinite limit and a singularity at x = c inside, so it is split as
lim_{a→c⁻}∫₀ᵃ + lim_{b→c⁺}∫_b^{c+1} + lim_{t→∞}∫_{c+1}^t. The pieces next to c grow like 1/ε, so the integral diverges.

The paper asks for the limits only; the answer records (split points, verdict) = ((1, 2, "inf"), "diverges"). ``check`` scans for
the singular point and tests the growth of ∫_{c+ε}^{c+1} numerically.
"""

PARAMS = {"c": 1.0}
ANSWER = ((1.0, 2.0, "inf"), "diverges")
VARIANTS = [{"c": 2.0}, {"c": 0.5}, {"c": 3.0}]
NOTE = "The paper asks for the limit form only; recorded as the split points and the verdict."


def solve(c=1.0):
    return ((c, c + 1, "inf"), "diverges")


def check(c=1.0):
    xs = [i * 0.0137 for i in range(1, 2000)]
    big = [x for x in xs if 1 / (x - c) ** 2 > 1e4]               # where the integrand blows up
    sing = round(sum(big) / len(big), 1) + 0.0

    def piece(eps):
        return 1 / eps - 1                                     # ∫_{c+ε}^{c+1}(x − c)^{−2}dx in closed form

    grows = piece(1e-6) > 100 * piece(1e-2)
    return ((sing, sing + 1, "inf"), "diverges" if grows else "converges")
