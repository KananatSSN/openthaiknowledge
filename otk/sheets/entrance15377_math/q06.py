"""ข้อ 6 — a² + 1 = a² − a gives a = −1; the quotient rule there gives 1/2.

``check`` finds a by halving and takes a small difference quotient."""
PARAMS = {'k': 1}
ANSWER = 0.5
TOL = 1e-6
VARIANTS = [{'k': 2}, {'k': 3}]


def solve(k=1):
    a = -k
    return (2 * a * (a - 1) - (a * a + k)) / (a - 1) ** 2


def check(k=1):
    def f(x):
        return (x * x + k) / (x - 1)
    lo, hi = -50.0, 0.0                 # f(x) − x = (x + k)/(x − 1) changes sign once
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if f(x) - x > 0 else (lo, x)
    return (f(lo + 1e-5) - f(lo - 1e-5)) / 2e-5
