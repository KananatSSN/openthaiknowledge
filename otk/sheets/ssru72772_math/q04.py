"""ข้อ 4 — A = {c + 1/(n² + 1) : n ∈ Z} (c = 0): every element exceeds c and 1/(n² + 1) < ε for |n| > 1/√ε, so inf A = c = 0 (not attained).

The answer is inf A. ``check`` takes the least element for |n| ≤ 1000 and the rounded element at n = 10⁹.
"""

PARAMS = {"c": 0.0}
ANSWER = 0.0
VARIANTS = [{"c": 2.0}, {"c": -1.5}, {"c": 0.25}]
TOL = 1e-6


def solve(c=0.0):
    return c


def check(c=0.0):
    terms = [c + 1 / (n * n + 1) for n in range(-1000, 1001)] + [round(c + 1 / (10 ** 18 + 1), 6)]
    return min(terms)
