"""ข้อ 18 — with u = log₅ x the equation is 2u² = 2 − 3u, so u = 1/2 or −2 and the product of the
solutions is 5^(−3/2) = √5/25.

The answer is the product of the solutions of x^(log₅ xᵏ) = A/xᵖ. ``check`` solves for each u,
checks each x in the original equation, and multiplies."""

import math

PARAMS = {'k': 2, 'A': 25, 'p': 3}
ANSWER = math.sqrt(5) / 25
VARIANTS = [{'p': 1}, {'k': 1, 'A': 125, 'p': 1}, {'k': 3, 'p': 2}]


def solve(k=2, A=25, p=3):
    return 5 ** (-p / k)


def check(k=2, A=25, p=3):
    log_a = math.log(A, 5)
    d = p * p + 4 * k * log_a
    xs = [5 ** ((-p + s * math.sqrt(d)) / (2 * k)) for s in (1, -1)]   # k u² + p u − log₅ A = 0
    for x in xs:
        assert math.isclose(x ** (math.log(x ** k, 5)), A / x ** p, rel_tol=1e-9)
    return xs[0] * xs[1]
