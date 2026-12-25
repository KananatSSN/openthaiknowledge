"""ข้อ 3 — (5x² − 1)² + (4y − 1)² = 0 leaves the points (±1/√5, ¼): a function, so ก is wrong. The domain is not the range: ข is right.

The 2 on the left is ``c``. The answer is (ก, ข). ``check`` solves for y at many x."""
from fractions import Fraction

PARAMS = {'c': 2}
ANSWER = (False, True)
VARIANTS = [{'c': 1}, {'c': 3}, {'c': 0}]


def solve(c):
    # (5x² − 1)² + (4y − 1)² = 2 − c; the domain is centred on 0 and the range on ¼
    return c < 2, c <= 2


def check(c):
    D, R, several = [], [], False
    for k in range(0, 101):
        u = Fraction(k, 100)                              # x²
        # 16y² − 8y + (25u² − 10u + c) = 0
        d = 64 - 64 * (25 * u * u - 10 * u + c)
        if d >= 0:
            root = float(d) ** 0.5
            ys = {(8 + root) / 32, (8 - root) / 32}
            several |= len(ys) > 1
            D += [float(u) ** 0.5, -float(u) ** 0.5]
            R += [(8 + root) / 32, (8 - root) / 32]
    differ = bool(D) and abs((max(D) + min(D)) - (max(R) + min(R))) > 1e-9
    return several, differ
