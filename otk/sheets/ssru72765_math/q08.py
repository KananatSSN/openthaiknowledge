"""ข้อ 6 — f(x) = x² + 23 on [0, 2] with P = {2j/n}: the right-end-point Riemann sum is Σ f(2j/n)·2/n = 4(n + 1)(2n + 1)/(3n²) + 46, and
I(f) = 8/3 + 46 = 146/3.

The answer is (the Riemann sum for n = 10, I(f)). ``solve`` uses the closed forms; ``check`` adds the terms and integrates by Simpson's rule.
"""

PARAMS = {"n": 10}
ANSWER = (4 * 11 * 21 / 300 + 46, 146 / 3)
VARIANTS = [{"n": 1}, {"n": 4}, {"n": 100}]
TOL = 1e-9
NOTE = ("The paper's n is symbolic; recorded at n = 10, with right end points as tags (the printed solution's choice; the question "
        "does not say). The limit I(f) does not depend on the tags.")


def _f(x):
    return (x - 1) * (x + 1) + 24


def solve(n=10):
    return (4 * (n + 1) * (2 * n + 1) / (3 * n * n) + 46, 146 / 3)


def check(n=10):
    S = sum(_f(2 * j / n) for j in range(1, n + 1)) * 2 / n
    m = 1000
    simpson = sum((1 if k in (0, m) else 4 if k % 2 else 2) * _f(2 * k / m) for k in range(m + 1)) * 2 / (3 * m)
    return (S, simpson)
