"""ข้อ 24 — d = −3 and a₁ = 8, so S₂₀ = −410, and Σ2i = 420.

``check`` writes the twenty terms out."""
PARAMS = {'a10': -19, 'a15': -34}
ANSWER = 10
VARIANTS = [{'a15': -29}, {'a10': -14}]


def solve(a10=-19, a15=-34):
    d = (a15 - a10) / 5
    return 10 * (2 * a10 + d) + 420             # a₁ + a₂₀ = a₁₀ + a₁₁


def check(a10=-19, a15=-34):
    d = next(k for k in range(-50, 51) if a10 + 5 * k == a15)
    return sum(a10 + (i - 10) * d + 2 * i for i in range(1, 21))
