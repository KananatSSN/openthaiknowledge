"""ข้อ 2 — f and f + g uniformly continuous ⇒ g = (f + g) − f is too (take the smaller of the two δ's for ε/2).

A proof item; the answer records the Lipschitz constant of g on [0, 1] for f(x) = ax and f + g = bx² ((a, b) = (1, 2)):
g′ = 2bx − a, so max(|a|, |2b − a|) = 3. ``check`` takes the largest difference quotient of g over a fine grid.
"""

PARAMS = {"a": 1.0, "b": 2.0}
ANSWER = 3.0
VARIANTS = [{"a": -2.0}, {"b": -1.0}, {"a": 4.0, "b": 1.0}]
TOL = 1e-3
NOTE = "A proof; recorded as the Lipschitz constant of g for one pair f, f + g, which gives the δ of uniform continuity."


def solve(a=1.0, b=2.0):
    return max(abs(a), abs(2 * b - a))


def check(a=1.0, b=2.0):
    def g(x):
        return b * x * x - a * x

    h = 1e-5
    return max(abs(g(x + h) - g(x)) / h for x in (i / 10000 for i in range(10000)))
