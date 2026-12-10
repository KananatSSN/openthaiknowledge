"""ข้อ 1.4 — Σ_{n≥0} 2^{2n+1}/5ⁿ = 2Σ(4/5)ⁿ = 2/(1 − 4/5) = 10 (with a in place of 4: 2/(1 − a/5)).

The answer is the sum. ``check`` adds 2000 terms.
"""

PARAMS = {"a": 4.0}
ANSWER = 10.0
VARIANTS = [{"a": 1.0}, {"a": 2.0}, {"a": -3.0}]
TOL = 1e-9


def solve(a=4.0):
    return 2 / (1 - a / 5)


def check(a=4.0):
    return sum(2 * (a / 5) ** n for n in range(2000))
