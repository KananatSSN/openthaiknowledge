"""ข้อ 32 — the equation comes to cos(x − 60°) = cos(2x + 30°): x = 270°, where sec x is not defined, or 10°, 130°, 250°. 390° = 13π/6.

``phi`` = 60 stands for the right side 3·tan 60°. ``check`` looks for sign changes and tests the printed equation."""
import math

PARAMS = {'phi': 60}
ANSWER = 13 * math.pi / 6
VARIANTS = [{'phi': 30}, {'phi': 75}, {'phi': 50}]


def solve(phi):
    return math.radians(sum(((2 * phi - 90 + 360 * k) / 3) % 360 for k in range(3)))


def check(phi):
    right = 3 * math.tan(math.radians(phi))

    def g(x):                                             # times (1 − 2 sin x)(1 + sin x), so that nothing is divided by 0
        s, c = math.sin(x), math.cos(x)
        return 4 * c * (1 + s) - c * (1 - 2 * s) - right * (1 - 2 * s) * (1 + s)
    xs = [2 * math.pi * (k + 0.123) / 7200 for k in range(7200)]
    total = 0
    for p, q in zip(xs, xs[1:]):
        if g(p) * g(q) < 0:
            for _ in range(80):
                m = (p + q) / 2
                p, q = (m, q) if g(m) * g(p) > 0 else (p, m)
            if abs(math.cos(p)) > 1e-6:                   # sec x and tan x are defined
                sec, tan = 1 / math.cos(p), math.tan(p)
                assert abs(4 / (sec - 2 * tan) - 1 / (sec + tan) - right) < 1e-6
                total += p
    return total
