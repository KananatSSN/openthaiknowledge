"""ข้อ 43 — with sides for sines: (a + c)² − b² = 3ac, so cos B = ½. 3·(4/3) + 3·4 = 16 and the root is 4.

3 is ``k`` and the weights under the root are ``w``. ``check`` fixes A and finds B by bisection."""
import math

PARAMS = {'k': 3, 'w': (3, 3)}
ANSWER = 4
VARIANTS = [{'k': 2.5}, {'w': (12, 5)}, {'k': 3.2, 'w': (1, 2)}]


def solve(k, w):
    c = (k - 2) / 2
    return math.sqrt(w[0] / (1 - c * c) + w[1] / (c * c))


def check(k, w):
    A = 0.7

    def g(B):
        C = math.pi - A - B
        a, b, c = math.sin(A), math.sin(B), math.sin(C)
        return (a - b + c) * (a + b + c) - k * a * c
    lo, hi = 1e-6, math.pi - A - 1e-6
    assert g(lo) * g(hi) < 0
    for _ in range(100):
        B = (lo + hi) / 2
        lo, hi = (B, hi) if g(B) * g(lo) > 0 else (lo, B)
    return math.sqrt(w[0] / math.sin(lo) ** 2 + w[1] / math.cos(lo) ** 2)
