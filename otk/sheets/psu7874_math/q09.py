"""ข้อ 9 — each person is infected only if both protections fail: 0.05 · 0.2 = 0.01, so at least one of ten is 1 − 0.99¹⁰ (option 5).

The answer is the probability. ``check`` adds the binomial terms for 1 to 10 infected."""

PARAMS = {'vac': 95, 'drug': 80, 'n': 10}
ANSWER = 1 - 0.99 ** 10
VARIANTS = [{'n': 5}, {'vac': 90}, {'drug': 50}]
TOL = 1e-12


def solve(vac=95, drug=80, n=10):
    p = (1 - vac / 100) * (1 - drug / 100)
    return 1 - (1 - p) ** n


def check(vac=95, drug=80, n=10):
    from math import comb
    p = (100 - vac) * (100 - drug) / 10000
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(1, n + 1))
