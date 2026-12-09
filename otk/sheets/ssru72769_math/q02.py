"""ข้อ 2 — f uniformly continuous on [0, 1] ⇒ g(x) = x² + f(x) is too (x² is Lipschitz with constant 2 on [0, 1]; add the two δ's for ε/2).

A proof item; the answer records the Lipschitz constant of g on [0, 1] for f(x) = mx (m = 1): g′ = 2x + m, so max(|m|, |2 + m|) = 3.
``check`` takes the largest difference quotient of g over a fine grid.
"""

PARAMS = {"m": 1.0}
ANSWER = 3.0
VARIANTS = [{"m": -1.0}, {"m": -5.0}, {"m": 0.0}]
TOL = 1e-3
NOTE = "A proof; recorded as the Lipschitz constant of g for a linear f, which gives the δ of uniform continuity."


def solve(m=1.0):
    return max(abs(m), abs(2 + m))


def check(m=1.0):
    def g(x):
        return x * x + m * x

    h = 1e-5
    return max(abs(g(x + h) - g(x)) / h for x in (i / 10000 for i in range(10000)))
