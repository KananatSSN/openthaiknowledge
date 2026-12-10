"""ข้อ 16 — a cube of surface 150 has side 5, so A = 125; a wheel of diameter ½ rolls ¼ as far a turn as one of radius 1, so B = 40.
A + B = 165, A − B = 85 and A + 2B = 205 hold, but 2AB = 10000, not 9980 (statement 4 is false).

The answer is the false statement. ``check`` rolls the wheels."""

from fractions import Fraction

PARAMS = {'surface': 150, 'turns': 10, 'r1': 1, 'd2': (1, 2)}
ANSWER = 4
VARIANTS = [{'surface': 96}, {'turns': 20}, {'d2': (1, 1)}]
NOTE = 'Variants change the data, so several statements can fail.'


def solve(surface=150, turns=10, r1=1, d2=(1, 2)):
    import math
    s = math.isqrt(surface // 6)
    A = s ** 3
    B = Fraction(turns * 2 * r1) / Fraction(*d2)
    sts = [A + B == 165, A - B == 85, A + 2 * B == 205, 2 * A * B == 9980]
    bad = [i + 1 for i, x in enumerate(sts) if not x]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(surface=150, turns=10, r1=1, d2=(1, 2)):
    import math
    s = next(k for k in range(1, 100) if 6 * k * k == surface)
    A = s ** 3
    dist = turns * 2 * math.pi * r1
    B = dist / (math.pi * d2[0] / d2[1])
    close = lambda a, b: abs(a - b) < 1e-9
    sts = [close(A + B, 165), close(A - B, 85), close(A + 2 * B, 205), close(2 * A * B, 9980)]
    bad = [i + 1 for i, x in enumerate(sts) if not x]
    return bad[0] if len(bad) == 1 else tuple(bad)
