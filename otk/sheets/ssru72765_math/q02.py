"""ข้อ 2 — f uniformly continuous on [0, 1] ⇒ g(x) = xf(x) is too: |g(x) − g(y)| ≤ |x||f(x) − f(y)| + |f(y)||x − y| ≤ |f(x) − f(y)| + M|x − y|.

A proof item; the answer records the Lipschitz constant of g on [0, 1] for f(x) = mx + q ((m, q) = (1, 1)): g′ = 2mx + q, so
max(|q|, |2m + q|) = 3. ``check`` takes the largest difference quotient of g over a fine grid.
"""

PARAMS = {"m": 1.0, "q": 1.0}
ANSWER = 3.0
VARIANTS = [{"m": -2.0}, {"q": -5.0}, {"m": 0.5, "q": 0.0}]
TOL = 1e-3
NOTE = "A proof; recorded as the Lipschitz constant of g for a linear f, which gives the δ of uniform continuity."


def solve(m=1.0, q=1.0):
    return max(abs(q), abs(2 * m + q))


def check(m=1.0, q=1.0):
    def g(x):
        return x * (m * x + q)

    h = 1e-5
    return max(abs(g(x + h) - g(x)) / h for x in (i / 10000 for i in range(10000)))
