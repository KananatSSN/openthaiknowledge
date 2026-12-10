"""ข้อ 1.23 — the wrong total 1500 counted 32 for 12 (+20) and 22 for 32 (−10): the true total is 1490, mean 29.8.

The answer is the true mean. ``check`` rebuilds a class with those errors."""

from fractions import Fraction

PARAMS = {'n': 50, 'mean': 30, 'e1': (12, 32), 'e2': (32, 22)}
ANSWER = 29.8
VARIANTS = [{'mean': 40}, {'e1': (12, 42)}, {'n': 40, 'e2': (32, 12)}]
TOL = 1e-9


def solve(n=50, mean=30, e1=(12, 32), e2=(32, 22)):
    total = n * mean - (e1[1] - e1[0]) - (e2[1] - e2[0])
    return float(Fraction(total, n))


def check(n=50, mean=30, e1=(12, 32), e2=(32, 22)):
    wrong = [mean] * (n - 2) + [e1[1], e2[1]]
    shift = n * mean - sum(wrong)
    wrong[0] += shift
    right = wrong[:-2] + [e1[0], e2[0]]
    return sum(right) / n
