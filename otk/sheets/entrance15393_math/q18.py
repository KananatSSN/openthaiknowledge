"""ข้อ 18 — (1 + sin x)/(1 − sin x) = ((1 + sin x)/cos x)², so 10^y = |sec x + tan x|.

``check`` compares the options at several angles."""
from math import cos, log10, sin, tan

PARAMS = {'flip': False}                        # the fraction upside down
ANSWER = '1'
VARIANTS = [{'flip': True}]


def solve(flip=False):
    return 'ไม่มี' if flip else '1'


def check(flip=False):
    X = (1.7, 2.1, 2.5, 3.0)
    opts = (lambda x: log10(abs(1 / cos(x) + tan(x))), lambda x: log10(abs(sin(x))) - log10(abs(cos(x))),
            lambda x: log10(abs(1 / sin(x) - 1 / tan(x))), lambda x: log10(abs(1 / cos(x))) + log10(abs(tan(x))))

    def y(x):
        r = (1 + sin(x)) / (1 - sin(x))
        return log10(1 / r if flip else r) / 2
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(abs(o(x) - y(x)) < 1e-9 for x in X)) or 'ไม่มี'
