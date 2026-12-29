"""ข้อ 54 — Q₃ − Q₁ = 4 and Q₃ + Q₁ = 6: mean 3, s = 2/0.67 = 2.98 and s² = 8.9.

``check`` puts the quartiles on a normal curve and tests the options to 2%."""
from math import erf, sqrt

PARAMS = {'qd': 2, 'coef': (2, 3)}
ANSWER = '1'
VARIANTS = [{'coef': (1, 3)}]


def _pick(mean, s):
    def near(a, b):
        return abs(a - b) < 0.02 * b
    truth = (near(mean, 3) and near(s * s, 8.88), near(mean, 6) and near(s * s, 8.88), near(mean, 6) and near(s, 2.98),
             near(mean, 3) and near(s * s, 2.98))
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t) or 'ไม่มี'


def solve(qd=2, coef=(2, 3)):
    return _pick(qd * coef[1] / coef[0], qd / 0.67)


def check(qd=2, coef=(2, 3)):
    q1 = next(k / 100 for k in range(-1000, 5000) if abs(2 * qd * coef[1] - coef[0] * (2 * k / 100 + 2 * qd)) < 1e-9)
    mean, lo, hi = q1 + qd, 0.1, 50.0
    for _ in range(100):                        # a quarter lies above Q₃
        s = (lo + hi) / 2
        lo, hi = (s, hi) if (1 - erf(qd / s / sqrt(2))) / 2 < 0.25 else (lo, s)
    return _pick(mean, lo)
