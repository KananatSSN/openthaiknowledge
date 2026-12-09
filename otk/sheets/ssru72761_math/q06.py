"""ข้อ 6 — xₙ = n/(n² + 1) is Cauchy: |xₘ − xₙ| ≤ 1/m + 1/n < ε once m, n > 2/ε (in R, Cauchy ⇔ convergent).

A proof by definition; the answer records the verdict for xₙ = nᵖ/(n² + 1) (p = 1). ``solve`` decides by degree (p ≤ 2 converges);
``check`` measures the spread of the terms with n between 10⁶ and 10⁸.
"""

PARAMS = {"p": 1}
ANSWER = "Cauchy"
VARIANTS = [{"p": 0}, {"p": 2}, {"p": 3}]


def solve(p=1):
    return "Cauchy" if p <= 2 else "not Cauchy"


def check(p=1):
    xs = [n ** p / (n * n + 1) for n in (10.0 ** 6, 3.0 * 10 ** 6, 10.0 ** 7, 10.0 ** 8)]
    return "Cauchy" if max(xs) - min(xs) < 1e-5 else "not Cauchy"
