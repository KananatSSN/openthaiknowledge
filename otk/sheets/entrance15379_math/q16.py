"""ข้อ 16 — f = 1/(x(1 − x)) is never 0, so g/f is defined wherever both are: R − {0, 1}; g is 0 only at −1.

``check`` tries each doubtful x."""
from fractions import Fraction as F

PARAMS = {'ask': False}
ANSWER = '4'
VARIANTS = [{'ask': True}]
_SAID = ({0, 1}, {0, 1}, {-1, 0, 1}, {-1, 0, 1})


def solve(ask=False):
    right = ({0, 1}, {0, 1}, {0, 1} | {-1}, {0, 1})
    return ', '.join(str(i) for i, (r, s) in enumerate(zip(right, _SAID), 1) if (r == s) == ask)


def check(ask=False):
    def f(x):
        return 1 / x + 1 / (1 - x)

    def g(x):
        return (1 - x * x) / (x * (1 - x))
    tests = (lambda x: f(x) + g(x), lambda x: f(x) * g(x), lambda x: f(x) / g(x), lambda x: g(x) / f(x))
    out = []
    for i, (t, s) in enumerate(zip(tests, _SAID), 1):
        gone = set()
        for k in range(-20, 21):
            try:
                t(F(k, 4))
            except ZeroDivisionError:
                gone.add(F(k, 4))
        if (gone == s) == ask:
            out.append(str(i))
    return ', '.join(out)
