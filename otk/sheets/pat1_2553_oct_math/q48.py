"""ข้อ 48 — 1 − 3b² = −107 gives b² = 36, and |k| = |b|·|3 − b²| = 6·33 = 198.

−107 is ``r``. ``check`` cubes 1 + bi for whole b."""
import math

PARAMS = {'r': -107}
ANSWER = 198
VARIANTS = [{'r': -2}, {'r': -11}, {'r': -26}]


def solve(r):
    b2 = (1 - r) / 3
    return math.sqrt(b2) * abs(3 - b2)


def check(r):
    out = {abs(z.imag) for b in range(-30, 31) for z in (complex(1, b) ** 3,) if abs(z.real - r) < 1e-9}
    return out.pop() if len(out) == 1 else None
