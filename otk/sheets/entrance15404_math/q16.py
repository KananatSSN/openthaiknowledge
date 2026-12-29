"""ข้อ 16 — The top of a normal curve is 1/(s√(2π)). For 2 the means must be compared too; 3 fails for data skewed to the left; s ≥ 0; s = s² = 1 is possible.

``check`` gives an example against each of the others."""
from math import exp, pi, sqrt

PARAMS = {'word': 'low'}                        # the curve of widely spread data
ANSWER = '1'
VARIANTS = [{'word': 'high'}]


def solve(word='low'):
    return '1' if word == 'low' else 'ไม่มี'


def check(word='low'):
    def top(s):
        return max(exp(-(k / 10 / s) ** 2 / 2) / (s * sqrt(2 * pi)) for k in range(-50, 51))

    def stat(x):
        m = sum(x) / len(x)
        return m, sqrt(sum((v - m) ** 2 for v in x) / len(x))
    one = (top(3) < top(1)) == (word == 'low')
    (m, s), (n, t) = stat((98, 102)), stat((1, 3))
    two = not s > t or s / m > t / n            # 2 against 1, but 2% against 50%
    x = (1, 5, 6, 6)
    three = stat(x)[0] > max(sorted(x)[1:3]) and stat(x)[0] > 6
    four = min(stat(v)[1] for v in ((1, 1), (0, 5), (-3, 3))) < 0
    five = all(abs(stat(v)[1] - stat(v)[1] ** 2) > 1e-12 for v in ((1, 3), (0, 5)))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if v) or 'ไม่มี'
