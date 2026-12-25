"""ข้อ 7 — (1 + tan A)(1 + tan B) = 2 gives tan(A + B) = 1, so A + B = 45° and tan²(22.5°) = 3 − 2√2.

The quantity is tanⁿ((A + B)/k). ``check`` picks several A, solves the condition for B, and evaluates."""
import math

PARAMS = {'k': 2, 'n': 2}
ANSWER = 3 - 2 * math.sqrt(2)
VARIANTS = [{'k': 3}, {'n': 1}, {'k': 4, 'n': 3}]


def solve(k, n):
    return math.tan(math.pi / 4 / k) ** n


def check(k, n):
    out = []
    for deg in (5, 13, 22.5, 40):
        A = math.radians(deg)
        B = math.atan(2 / (1 + math.tan(A)) - 1)
        assert 0 < B < math.pi / 2
        out.append(math.tan((A + B) / k) ** n)
    assert max(out) - min(out) < 1e-12
    return out[0]
