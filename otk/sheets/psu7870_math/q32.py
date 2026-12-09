"""ข้อ 32 — ∠ABD = 90° makes AD a diameter d; Ptolemy gives √(d² − 9)·√(d² − 5) = 3√5 + √5·d, satisfied by d = 5.

The answer is the diameter. ``sq`` are AB², BC², CD². ``solve`` bisects Ptolemy's equation; ``check`` bisects on the three chords'
arcs filling a semicircle."""

PARAMS = {'sq': (5, 5, 9)}
ANSWER = 5.0
VARIANTS = [{'sq': (4, 4, 4)}, {'sq': (9, 9, 16)}, {'sq': (1, 4, 9)}]
TOL = 1e-9


def solve(sq=(5, 5, 9)):
    import math
    ab2, bc2, cd2 = sq
    g = lambda d: math.sqrt(d * d - cd2) * math.sqrt(d * d - ab2) - math.sqrt(ab2 * cd2) - math.sqrt(bc2) * d
    lo, hi = math.sqrt(max(sq)), 1000.0
    for _ in range(300):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if g(m) < 0 else (lo, m)
    return lo


def check(sq=(5, 5, 9)):
    import math
    f = lambda d: sum(2 * math.asin(math.sqrt(L) / d) for L in sq) - math.pi
    lo, hi = math.sqrt(max(sq)), 1000.0
    for _ in range(300):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) > 0 else (lo, m)
    return lo
