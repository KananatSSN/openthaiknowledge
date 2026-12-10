"""ข้อ 6 — xₙ = 1/(n(n + 1)) is Cauchy: |xₘ − xₙ| < 1/min(m, n) < ε once m, n > 1/ε.

A proof by definition; the answer records the verdict for xₙ = nᵖ/(n(n + 1)) (p = 0). ``solve`` decides by degree (p ≤ 2 converges);
``check`` measures the spread of the terms with n between 10⁶ and 10⁸.
"""

PARAMS = {"p": 0}
ANSWER = "Cauchy"
VARIANTS = [{"p": 1}, {"p": 2}, {"p": 3}]
NOTE = "A proof; recorded as the verdict."


def solve(p=0):
    return "Cauchy" if p <= 2 else "not Cauchy"


def check(p=0):
    xs = [n ** p / (n * (n + 1)) for n in (10.0 ** 6, 3.0 * 10 ** 6, 10.0 ** 7, 10.0 ** 8)]
    return "Cauchy" if max(xs) - min(xs) < 1e-5 else "not Cauchy"
