"""ข้อ 6 — xₙ = √(n + c) − √n (c = 1) = c/(√(n + c) + √n) is Cauchy: |xₘ − xₙ| < c/√min(m, n) < ε for m, n > c²/ε².

A proof by definition; the answer records the verdict for xₙ = (n + c)^q − n^q (q = 1/2). ``solve`` decides by q (q ≤ 1 converges);
``check`` measures the spread of the terms at n = 10¹², 10¹³, 10¹⁴.
"""

PARAMS = {"c": 1.0, "q": 0.5}
ANSWER = "Cauchy"
VARIANTS = [{"c": 3.0}, {"q": 1.0}, {"q": 1.5}]
NOTE = "A proof; recorded as the verdict."


def solve(c=1.0, q=0.5):
    return "Cauchy" if q <= 1 else "not Cauchy"


def check(c=1.0, q=0.5):
    xs = [(n + c) ** q - n ** q for n in (10.0 ** 12, 10.0 ** 13, 10.0 ** 14)]
    return "Cauchy" if max(xs) - min(xs) < 1e-5 else "not Cauchy"
