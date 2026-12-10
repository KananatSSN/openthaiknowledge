"""ข้อ 2 — f uniformly continuous ⇒ g(x) = x + f(x) is too (|g(x) − g(y)| ≤ |x − y| + |f(x) − f(y)|; take δ = min(ε/2, δ_f(ε/2))).

A proof item; the answer records the Lipschitz constant of g for f(x) = sin(cx) (c = 1): 1 + |c| = 2, so δ = ε/(1 + |c|) works.
``check`` takes the largest difference quotient of g over a fine grid on [−10, 10].
"""

import math

PARAMS = {"c": 1.0}
ANSWER = 2.0
VARIANTS = [{"c": 3.0}, {"c": 0.5}, {"c": -2.0}]
TOL = 1e-4
NOTE = "A proof; recorded as the Lipschitz constant 1 + |c| of g for f(x) = sin(cx), which gives the δ of uniform continuity."


def solve(c=1.0):
    return 1 + abs(c)


def check(c=1.0):
    h = 1e-4
    xs = [-10 + i * 0.001 for i in range(20001)]
    return max(abs((x + h + math.sin(c * (x + h))) - (x + math.sin(c * x))) / h for x in xs)
