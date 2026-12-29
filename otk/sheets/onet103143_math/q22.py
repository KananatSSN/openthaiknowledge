"""ข้อ 22 — r³ = −64/8 = −8, so r = −2, a₁ = −4 and S₁₀ = −4(1 − 1024)/3 = 1,364.

``check`` finds r by trial and adds the terms."""
from fractions import Fraction

PARAMS = {'a2': 8, 'a5': -64, 'n': 10}
ANSWER = 1364
VARIANTS = [{'a5': 64}, {'a2': 6, 'a5': -162, 'n': 6}]


def solve(a2=8, a5=-64, n=10):
    cube = a5 / a2
    r = round(abs(cube) ** (1 / 3)) * (1 if cube > 0 else -1)
    return a2 / r * (1 - r ** n) / (1 - r)


def check(a2=8, a5=-64, n=10):
    r = next(r for r in range(-20, 21) if r and a2 * r ** 3 == a5)
    return float(sum(Fraction(a2, r) * r ** k for k in range(n)))
