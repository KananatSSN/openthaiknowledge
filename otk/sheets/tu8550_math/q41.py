"""ข้อ 41 — with s = √(x − 1), √(4s² + 9) = 6 + s gives s² − 4s − 9 = 0, s = 2 + √13 and x = 18 + 4√13 (the only solution).

The answer is the sum of solutions. ``check`` bisects on the original equation."""

PARAMS = {'rhs': 6}
ANSWER = 32.42220510185596
VARIANTS = [{'rhs': 4}, {'rhs': 8}, {'rhs': 10}]
TOL = 1e-6
NOTE = '18 + 4√13 ≈ 32.42; every variant has a single solution.'


def solve(rhs=6):
    import math
    # 4s^2 + 9 = (rhs + s)^2  ->  3s^2 - 2 rhs s + 9 - rhs^2 = 0
    d = 4 * rhs * rhs - 12 * (9 - rhs * rhs)
    out = 0.0
    for sg in (1, -1):
        s = (2 * rhs + sg * math.sqrt(d)) / 6
        if s >= 0:
            out += s * s + 1
    return out


def check(rhs=6):
    import math
    f = lambda x: math.sqrt(4 * x + 5) - math.sqrt(x - 1) - rhs
    xs = [1 + i * 0.01 for i in range(200000)]
    tot = 0.0
    for a, b in zip(xs, xs[1:]):
        if f(a) == 0 or f(a) * f(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                if f(a) * f(m) <= 0:
                    b = m
                else:
                    a = m
            tot += a
    return tot
