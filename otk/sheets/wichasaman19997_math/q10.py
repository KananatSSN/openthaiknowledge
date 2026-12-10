"""ข้อ 10 — the 100 numbers total 8000 and the 10 drawn total 755, so the other 90 average 7245/90 = 80.5.

The answer is the mean of the rest. ``check`` builds a concrete list with both means."""

from fractions import Fraction

PARAMS = {'n': 100, 'mean': 80, 'k': 10, 'mean_k': Fraction(151, 2)}
ANSWER = Fraction(161, 2)
VARIANTS = [{'mean_k': 85}, {'n': 50, 'k': 20, 'mean_k': 70}, {'n': 30, 'mean': 12, 'k': 5, 'mean_k': 15}]


def solve(n=100, mean=80, k=10, mean_k=Fraction(151, 2)):
    return (n * mean - k * mean_k) / Fraction(n - k)


def check(n=100, mean=80, k=10, mean_k=Fraction(151, 2)):
    drawn = [mean_k + (j - (k - 1) / Fraction(2)) for j in range(k)]
    rest_total = n * mean - sum(drawn)
    rest = [rest_total / (n - k) + (-1) ** j for j in range(n - k - (n - k) % 2)]
    rest += [rest_total - sum(rest)] if (n - k) % 2 else []
    return sum(rest) / len(rest)
