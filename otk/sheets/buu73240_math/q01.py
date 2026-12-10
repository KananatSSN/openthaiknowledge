"""ข้อ 1 — 2/1, −3/4, 4/9, −5/16, …: aₙ = (−1)^{n+1}(n + 1)/n^p (p = 2); |aₙ| ≈ 1/n^{p−1} → 0, so the sequence converges to 0.

The answer is ("converges", 0) or ("diverges", "DNE"). ``check`` evaluates aₙ at n = 10⁹ and 10⁹ + 1.
"""

PARAMS = {"p": 2.0}
ANSWER = ("converges", 0.0)
VARIANTS = [{"p": 1.0}, {"p": 0.5}, {"p": 3.0}]
TOL = 1e-9


def solve(p=2.0):
    return ("converges", 0.0) if p > 1 else ("diverges", "DNE")


def check(p=2.0):
    def a(n):
        return (-1) ** (n + 1) * (n + 1) / n ** p

    n = 10 ** 9
    if abs(a(n)) < 1e-6 and abs(a(n + 1)) < 1e-6:
        return ("converges", 0.0)
    return ("diverges", "DNE")
