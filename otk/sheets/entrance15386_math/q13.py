"""ข้อ 13 — log₂(1/x) = −log₂ x falls; 1 and 2 are (1/sin² 18°)ˣ and (1/cos² 18°)ˣ, which rise.

``check`` compares values in small steps."""
from math import cos, log, pi, sin

PARAMS = {'power': -2}
ANSWER = '4'
VARIANTS = [{'power': 2}]


def solve(power=-2):
    return '4' if power < 0 else '1, 2, 4'


def check(power=-2):
    t = pi / 10
    f = ((lambda x: sin(t) ** (power * x), -3), (lambda x: cos(t) ** (power * x), -3), (lambda x: abs(log(1 / x) / log(2)), 0.1),
         (lambda x: log(1 / x) / log(2), 0.1))
    out = []
    for i, (g, start) in enumerate(f, 1):
        v = [g(start + k / 20) for k in range(80)]
        if all(q < p for p, q in zip(v, v[1:])):
            out.append(str(i))
    return ', '.join(out)
