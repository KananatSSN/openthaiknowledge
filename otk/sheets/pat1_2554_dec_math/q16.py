"""ข้อ 16 — tan c = 1: arctan ¾ + arctan 3/5 has the tangent 27/11, and taking off 8/19 leaves 1. Then 5x/(1 − 6x²) = 1, x = 1/6 or −1; for
negative x the left side is more than 90°, so A = {1/6}.

``m`` are the 2 and 3 in 1/(2x) and 1/(3x). ``check`` evaluates c and scans the printed equation, with arccot in (0, π)."""
import math

PARAMS = {'m': (2, 3)}
ANSWER = 1 / 6
TOL = 1e-7
VARIANTS = [{'m': (1, 2)}, {'m': (1, 5)}, {'m': (4, 7)}]


def solve(m):
    p, q = m
    return (-(p + q) + math.sqrt((p + q) ** 2 + 4 * p * q)) / (2 * p * q)


def check(m):
    arccot = lambda v: math.pi / 2 - math.atan(v)
    c = math.asin(3 / 5) + arccot(5 / 3) - math.atan(8 / 19)
    g = lambda x: arccot(1 / (m[0] * x)) + arccot(1 / (m[1] * x)) - c
    product = 1.0
    for sign in (-1, 1):
        xs = [sign * (0.00037 + k / 200) for k in range(4000)]
        for a, b in zip(xs, xs[1:]):
            if g(a) * g(b) < 0:
                for _ in range(60):
                    t = (a + b) / 2
                    a, b = (t, b) if g(t) * g(a) > 0 else (a, t)
                product *= a
    return product
