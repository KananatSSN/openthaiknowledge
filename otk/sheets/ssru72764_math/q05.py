"""ข้อ 5 — xₙ → x and xₙ + yₙ → s ⇒ yₙ = (xₙ + yₙ) − xₙ → s − x.

A proof item; the answer records lim yₙ for xₙ = a + 1/n and xₙ + yₙ = b + (−1)ⁿ/n ((a, b) = (1, 3)): b − a = 2. ``solve`` uses the
difference of the limits; ``check`` evaluates yₙ far out.
"""

PARAMS = {"a": 1.0, "b": 3.0}
ANSWER = 2.0
VARIANTS = [{"a": 0.0}, {"b": -1.5}, {"a": 4.0, "b": 4.0}]
TOL = 1e-6
NOTE = "A proof; recorded as lim yₙ for one pair of convergent sequences."


def solve(a=1.0, b=3.0):
    return b - a


def check(a=1.0, b=3.0):
    n = 10 ** 8
    return round((b + (-1) ** n / n) - (a + 1 / n), 6)
