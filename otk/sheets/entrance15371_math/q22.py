"""ข้อ 22 — the middle part is x − ½: it meets −3/2 at −1 and ½ at 1, where 1/(1 + √x) starts too.

``check`` compares values close to each point."""
from math import sqrt

PARAMS = {'left': -1.5}
ANSWER = '(1), (2)'
VARIANTS = [{'left': -1}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(left=-1.5):
    return _label(left == -1.5, True)


def check(left=-1.5):
    def f(x):
        return left if x <= -1 else (2 * x * x + x - 1) / (2 * (x + 1)) if x <= 1 else (1 - sqrt(x)) / (1 - x)
    return _label(*(max(abs(f(p + 1e-6) - f(p)), abs(f(p - 1e-6) - f(p))) < 1e-4 for p in (-1, 1)))
