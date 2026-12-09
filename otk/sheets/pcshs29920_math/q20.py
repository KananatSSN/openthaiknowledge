"""ข้อ 2.10 — the five scores add to 60 (mean 12); the true mean is 10, so Fah scored 24 − 10 = 14. With a sixth pupil the mean is 12:
72 − 50 = 22, which is 8 more than Fah.

The answer is the difference. ``check`` tries Fah's and the new pupil's scores."""

from fractions import Fraction

PARAMS = {'scores': (8, 12, 6, 10, 24), 'over': 2, 'new_mean': 12}
ANSWER = 8
VARIANTS = [{'over': 1}, {'new_mean': 13}, {'scores': (8, 12, 6, 10, 29)}]


def solve(scores=(8, 12, 6, 10, 24), over=2, new_mean=12):
    n = len(scores)
    fah = scores[-1] - over * n
    new = new_mean * (n + 1) - (sum(scores) - over * n)
    return new - fah


def check(scores=(8, 12, 6, 10, 24), over=2, new_mean=12):
    n = len(scores)
    for fah in range(0, 200):
        if Fraction(sum(scores), n) - Fraction(sum(scores[:-1]) + fah, n) == over:
            for new in range(0, 400):
                if Fraction(sum(scores[:-1]) + fah + new, n + 1) == new_mean:
                    return new - fah
    return None
