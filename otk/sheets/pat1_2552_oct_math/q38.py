"""ข้อ 38 — z = |w|² − 6 is real, so w = z + 2i and z² + 4 = z + 6: z = 2 (−1 puts w left of the axis). 2 + 2 = 4.

6 is ``k``. ``check`` tries whole a and b."""
import math

PARAMS = {'k': 6}
ANSWER = 4
VARIANTS = [{'k': 10}, {'k': 16}, {'k': 24}]


def solve(k):
    return (1 + math.sqrt(4 * k - 15)) / 2 + 2


def check(k):
    out = []
    for a in range(0, 30):
        for b in range(0, 30):
            w = complex(a, b)
            z = w.conjugate() + 2j
            if w != 0 and a * a + b * b == z + k:
                out.append(a + b)
    return out[0] if len(out) == 1 else None
