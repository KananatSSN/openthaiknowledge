"""ข้อ 6 — (3·3ˣ − 2ˣ)(3ˣ − 2) = 0 gives x = log_(2/3) 3 and log₃ 2, so (3/2)^(ab) = 1/2.

``k`` is the 2 of 3ˣ = 2: the equation is 3·9ˣ + k·2ˣ = 6ˣ + 3k·3ˣ. ``check`` finds the roots by bisection."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = Fraction(1, 2)
VARIANTS = [{'k': 4}, {'k': 5}, {'k': Fraction(1, 2)}]


def solve(k):
    # (3/2)^a = 1/3 and 3^b = k
    return 1 / Fraction(k)


def check(k):
    k = float(k)
    g = lambda x: 3 ** (2 * x + 1) + k * 2 ** x - 6 ** x - 3 * k * 3 ** x
    xs = [-5.0037 + j / 100 for j in range(900)]
    out = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            out.append(a)
    return 1.5 ** (out[0] * out[1]) if len(out) == 2 else None
