"""ข้อ 28 — Each bracket is 2i sin((2k − 1)x), and Σ sin((2k − 1)x) = sin² nx/sin x. (The copy's editor corrected this question.)

``check`` adds the exponentials and tests the options."""
from cmath import exp
from math import sin

PARAMS = {'half': False}                        # each bracket is divided by −4
ANSWER = '1'
VARIANTS = [{'half': True}]


def solve(half=False):
    return '2' if half else '1'                 # 2i/(−4) = 1/(2i)


def check(half=False):
    ok = {'1', '2', '3', '4'}
    for n in (1, 2, 5):
        for x in (0.3, 0.7):
            s = sum(exp(1j * (2 * k - 1) * x) - exp(-1j * (2 * k - 1) * x) for k in range(1, n + 1)) / (-4 if half else 1)
            a, b = sin(n * x), sin(x)
            for i, v in enumerate((2j * a * a / b, a * a / (2j * b), 1j * b * b / (2 * a), 2j * b * b / a), 1):
                if abs(v - s) > 1e-9:
                    ok.discard(str(i))
    return ', '.join(sorted(ok)) or '5'
