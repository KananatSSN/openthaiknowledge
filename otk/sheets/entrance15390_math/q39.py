"""ข้อ 39 — 60 is the middle of 40 and 80 and of 50 and 70, so B = D and A = F.

``check`` works the shares out on the normal curve."""
from math import erf, sqrt

PARAMS = {'mean': 60}
ANSWER = '3'
VARIANTS = [{'mean': 55}, {'mean': 65}]


def solve(mean=60):
    return '3' if mean == 60 else '1' if mean < 60 else 'ไม่มี'


def check(mean=60):
    def below(x):
        return 50 * (1 + erf((x - mean) / 10 / sqrt(2)))
    F_, D, C, B, A = below(40), below(50) - below(40), below(70) - below(50), below(80) - below(70), 100 - below(80)
    truth = (A < F_ - 1e-9, abs(C - B - D) < 1e-6, abs(B - D) < 1e-9, abs(A + B + C - D - F_) < 1e-6)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t) or 'ไม่มี'
