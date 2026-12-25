"""ข้อ 24 — ก: Q₃ − Q₁ = 40 and Q₃ + Q₁ = 60 give 10 and 50. ข: the mean is 24 and the variance (20480 + 19600)/60 − 576 = 92, not 36.
Only ก.

``between`` is the (10, 50) of ก, ``girls`` the variance 90 and ``claim`` the 36. ``check`` tries whole quartiles and builds
the 60 scores."""
import math
from fractions import Fraction

PARAMS = {'between': (10, 50), 'girls': 90, 'claim': 36}
ANSWER = 'ก'
VARIANTS = [{'claim': 92}, {'between': (10, 40)}, {'girls': 6}]


def solve(between, girls, claim):
    half, total = 20, Fraction(20) / Fraction(2, 3)      # (Q₃ + Q₁)/2 = 30
    pooled = Fraction(20 * 32 ** 2 + 40 * (girls + 400), 60) - 24 ** 2
    return ('ก' if tuple(between) == (total - half, total + half) else '') + ('ข' if pooled == claim else '') or 'ไม่มี'


def check(between, girls, claim):
    fits = [(a, b) for a in range(1, 200) for b in range(a + 1, 200) if b - a == 40 and 3 * (b - a) == 2 * (b + a)]
    s = math.sqrt(girls)
    scores = [32] * 20 + [20 + s] * 20 + [20 - s] * 20
    mean = sum(scores) / 60
    spread = sum((v - mean) ** 2 for v in scores) / 60
    return ('ก' if fits == [tuple(between)] else '') + ('ข' if abs(spread - claim) < 1e-9 else '') or 'ไม่มี'
