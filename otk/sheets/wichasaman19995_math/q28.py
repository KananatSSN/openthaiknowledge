"""ข้อ 28 — for m = 2k the median is the mean of 1/(k(k+1)) and 1/((k+1)(k+2)), which is 1/(k(k+2)) = 1/120:
k = 10, m = 20. The terms telescope to 1 − 1/21, so the mean is (20/21)/20 = 1/21.

The answer is the mean when the median is 1/D (None unless one m fits). ``check`` builds each list."""

from fractions import Fraction
import math

PARAMS = {'D': 120}
ANSWER = Fraction(1, 21)
VARIANTS = [{'D': 48}, {'D': 30}, {'D': 24}]


def solve(D=120):
    ms = []
    k = math.isqrt(D + 1) - 1                      # k(k + 2) = (k + 1)² − 1
    if k > 0 and k * (k + 2) == D:
        ms.append(2 * k)
    n = (math.isqrt(4 * D + 1) - 1) // 2           # odd m: the middle term n(n + 1) = D
    if n > 0 and n * (n + 1) == D:
        ms.append(2 * n - 1)
    return Fraction(1, ms[0] + 1) if len(ms) == 1 else None   # Σ = m/(m + 1)


def check(D=120):
    means = set()
    for m in range(1, 400):
        a = [Fraction(1, n * (n + 1)) for n in range(1, m + 1)]
        s = sorted(a)
        med = s[m // 2] if m % 2 else (s[m // 2 - 1] + s[m // 2]) / 2
        if med == Fraction(1, D):
            means.add(sum(a) / m)
    return means.pop() if len(means) == 1 else None
