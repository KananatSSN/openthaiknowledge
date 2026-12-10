"""ข้อ 8 — xₙ = 1/n^q (q = 1) is Cauchy: |1/m − 1/n| < 1/min(m, n) < ε for m, n > 1/ε (q > 0; q = 0 is constant; q < 0 is unbounded).

A proof item; the answer records the verdict. ``solve`` decides by q; ``check`` measures the spread of the terms with n between 10⁶ and
10⁸.
"""

PARAMS = {"q": 1.0}
ANSWER = "Cauchy"
VARIANTS = [{"q": 0.5}, {"q": 0.0}, {"q": -1.0}]
NOTE = "A proof; recorded as the verdict."


def solve(q=1.0):
    return "Cauchy" if q >= 0 else "not Cauchy"


def check(q=1.0):
    xs = [n ** -q for n in (10.0 ** 6, 3.0 * 10 ** 6, 10.0 ** 7, 10.0 ** 8)]
    return "Cauchy" if max(xs) - min(xs) < 1e-2 else "not Cauchy"
