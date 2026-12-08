"""ข้อ 5 — lim_{x→1} (1 − √x)/(1 − xⁿ) (n = 2) = 1/(2n) = 1/4. ``check`` evaluates near 1 from both sides."""

PARAMS = {"n": 2}
ANSWER = 0.25
VARIANTS = [{"n": 1}, {"n": 3}, {"n": 4}]
TOL = 1e-6


def solve(n=2):
    return 1 / (2 * n)


def check(n=2):
    vals = [(1 - x ** 0.5) / (1 - x ** n) for x in (1 - 1e-7, 1 + 1e-7)]
    return sum(vals) / 2
