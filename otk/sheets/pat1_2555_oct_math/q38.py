"""ข้อ 38 — with t = x² + 3: P(t) = 3(t − 3)² + 24(t − 3) + 40 = 3t² + 6t − 5. P(2) = 19, f(2) = 8 + 12 − 10 = 10 and √9 = 3.

P(x² + 3) = 3x⁴ + ``b``x² + ``c``. ``check`` takes P at three values of t."""
import math

PARAMS = {'b': 24, 'c': 40}
ANSWER = 3
VARIANTS = [{'c': 47}, {'b': 25}, {'b': 20, 'c': 30}]


def solve(b, c):
    q, r = b - 18, 27 - 3 * b + c
    return math.sqrt((12 + 2 * q + r) - (8 + 2 * q + 2 * r))


def check(b, c):
    at = {x * x + 3: 3 * x ** 4 + b * x * x + c for x in (0, 1, 2)}

    def P(t):                                             # through the three points
        total = 0
        for u, v in at.items():
            for w in at:
                if w != u:
                    v = v * (t - w) / (u - w)
            total += v
        return total
    area = 2 * (P(0) + 4 * P(1) + P(2)) / 6
    return round(math.sqrt(P(2) - area), 9)
