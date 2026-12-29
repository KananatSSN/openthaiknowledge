"""ข้อ 36 — in 2546 the real wages are 169/1.3 = 130 and 168/1.4 = 120; ภูเก็ต had 168/1.2 = 140 the year before.

``check`` compares by cross-multiplying."""
from fractions import Fraction as F

PARAMS = {'wage': (165, 169, 168, 168), 'cpi': (110, 130, 120, 140)}
ANSWER = 'ไม่มี'
VARIANTS = [{'wage': (165, 156, 168, 168)}, {'cpi': (110, 130, 140, 140)}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(wage=(165, 169, 168, 168), cpi=(110, 130, 120, 140)):
    real = [F(100 * w, c) for w, c in zip(wage, cpi)]
    return _label(real[1] == real[3] == 120, real[2] == real[3])


def check(wage=(165, 169, 168, 168), cpi=(110, 130, 120, 140)):
    return _label(100 * wage[1] == 120 * cpi[1] and 100 * wage[3] == 120 * cpi[3], wage[2] * cpi[3] == wage[3] * cpi[2])
