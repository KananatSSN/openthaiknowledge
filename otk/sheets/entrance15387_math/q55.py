"""ข้อ 55 — z = −1 at 40 and z = 2 at 70: s = 10 and the mean is 50; above 30 are 97.73%.

``check`` tries whole means and deviations on the normal curve."""
from math import erf, sqrt

PARAMS = {'cv': 20, 'share': 90}
ANSWER = '(1)'
VARIANTS = [{'share': 97.73}, {'cv': 25}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(cv=20, share=90):
    s = (70 - 40) / 3
    m = 40 + s
    return _label(abs(100 * s / m - cv) < 1e-9, abs(share - 97.73) < 1e-9)


def check(cv=20, share=90):
    def below(x, m, s):
        return 50 * (1 + erf((x - m) / s / sqrt(2)))
    m, s = min(((m, s) for m in range(35, 71) for s in range(1, 31)),
               key=lambda p: abs(below(40, *p) - 15.87) + abs(100 - below(70, *p) - 2.27))
    return _label(100 * s == cv * m, abs(100 - below(30, m, s) - share) < 0.05)
