"""ข้อ 12 — (1) needs a − b and 1/√a − 1/√b to be equal, but they have opposite signs; (2) holds when √a + √b = 1/√(ab).

``s`` and ``t`` are the signs before the roots in (1) and (2). The answer is ((1), (2)). ``check`` looks for b ≠ a by sign changes."""
import math

PARAMS = {'s': 1, 't': -1}
ANSWER = (False, True)
VARIANTS = [{'s': -1}, {'t': 1}, {'s': -1, 't': 1}]


def solve(s, t):
    return s < 0, t < 0


def check(s, t):
    def found(sign):
        for a in (0.1, 0.25, 0.7, 1, 2, 5):
            g = lambda b: a + sign / math.sqrt(b) - b - sign / math.sqrt(a)
            B = [0.0101 * 1.02 ** k for k in range(500)]
            for p, q in zip(B, B[1:]):
                if not p <= a <= q and g(p) * g(q) < 0:
                    return True
        return False
    return found(s), found(t)
