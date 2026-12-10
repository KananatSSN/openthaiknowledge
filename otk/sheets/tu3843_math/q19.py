"""ข้อ 19 — boats at depressions 60°, 45°, 30° lie h/√3, h and h√3 from the cliff; h(1 − 1/√3) = 6 makes the second gap h(√3 − 1) = 6√3.

The answer is the gap in metres. ``check`` finds h by bisection."""

PARAMS = {'gap': 6, 'angles': (60.0, 45.0, 30.0)}
ANSWER = 10.392304845413264
VARIANTS = [{'gap': 10}, {'angles': (60.0, 45.0, 20.0)}, {'angles': (70.0, 50.0, 30.0)}]
TOL = 1e-6
NOTE = 'The boats are read in one line on the same side of the cliff; 6√3 ≈ 10.39 m.'


def solve(gap=6, angles=(60.0, 45.0, 30.0)):
    import math
    d = [1 / math.tan(math.radians(a)) for a in angles]
    h = gap / (d[1] - d[0])
    return h * (d[2] - d[1])


def check(gap=6, angles=(60.0, 45.0, 30.0)):
    import math
    lo, hi = 0.0, 1e6
    pos = lambda h, a: h / math.tan(math.radians(a))
    for _ in range(300):
        h = (lo + hi) / 2
        if pos(h, angles[1]) - pos(h, angles[0]) < gap:
            lo = h
        else:
            hi = h
    return pos(lo, angles[2]) - pos(lo, angles[1])
