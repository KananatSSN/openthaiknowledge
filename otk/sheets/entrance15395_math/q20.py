"""ข้อ 20 — z = h(cot y − cot x) = h sin(x − y)/(sin x sin y), and 2 sin x sin y = cos(x − y) − cos(x + y).

``check`` places the ships and compares the options."""
from math import cos, sin, tan

PARAMS = {'near': 'x'}                          # the nearer ship is seen at the angle x, or y
ANSWER = '1'
VARIANTS = [{'near': 'y'}]


def solve(near='x'):
    return '1' if near == 'x' else '2'


def check(near='x'):
    opts = (lambda x, y: (cos(x - y) - cos(x + y)) / sin(x - y), lambda x, y: (cos(x + y) - cos(x - y)) / sin(x - y),
            lambda x, y: 1 / tan(x - y) - 1 / tan(x + y), lambda x, y: 1 / tan(x + y) - 1 / tan(x - y))
    A = ((0.9, 0.5), (1.2, 0.3), (0.7, 0.6))
    ok = []
    for i, o in enumerate(opts, 1):
        good = True
        for steep, flat in A:
            z = 10 / tan(flat) - 10 / tan(steep)
            x, y = (steep, flat) if near == 'x' else (flat, steep)
            good = good and abs(z / 2 * o(x, y) - 10) < 1e-9
        if good:
            ok.append(str(i))
    return ', '.join(ok)
