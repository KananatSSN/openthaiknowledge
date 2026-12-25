"""ข้อ 26 — b = √a; at 0, a − 3b = −2 gives b = 1 or 2; at π, c² = π − 1 − 2b needs b = 1: two triples, and the limit is −1 − 2b = −3.

``s`` is the 2 = √4. The answer is (members of A, limit). ``check`` finds b by bisection and the jumps from values of f."""
import math
from fractions import Fraction

PARAMS = {'s': 2}
ANSWER = (2, -3)
TOL = 1e-5
VARIANTS = [{'s': Fraction(5, 4)}, {'s': Fraction(11, 16)}, {'s': Fraction(44, 25)}]


def solve(s):
    d = math.sqrt(9 - 4 * s)
    # f(π) = sin(aπ)/π − 2b (the sine is 0 for a = 1 and 4) must be 1 − π + c²
    squares = [math.pi - 1 - 2 * b + math.sin(b * b * math.pi) / math.pi for b in ((3 - d) / 2, (3 + d) / 2)]
    good = [c2 for c2 in squares if c2 > 0]
    assert len(good) == 1
    return 2, good[0] - math.pi


def check(s):
    s = float(s)
    left = lambda a, b, x: math.sqrt(a * x * x + s * s) / (b * x - 1)
    middle = lambda a, b, x: math.sin(a * x) / x + b * (x - 3 * math.pi) / math.pi
    right = lambda c2, x: 1 / (math.hypot(x - math.pi, 1) + x - math.pi) - math.pi + c2    # √(u² + 1) − u, written safely
    jump = lambda b: middle(b * b, b, 1e-7) - left(b * b, b, 0)
    bs = [0.0037 + k / 100 for k in range(600)]
    count, limit = 0, None
    for p, q in zip(bs, bs[1:]):
        if jump(p) * jump(q) < 0:
            for _ in range(60):
                m = (p + q) / 2
                p, q = (m, q) if jump(m) * jump(p) > 0 else (p, m)
            assert abs(left(p * p, p, -1e8) + 1) < 1e-6
            c2 = middle(p * p, p, math.pi) - right(0, math.pi)
            if c2 > 0:
                count, limit = count + 2, right(c2, 1e8)
    return count, limit
