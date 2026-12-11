"""ข้อ 29 — a₁a₂…aₙ = a₁ⁿ r^(n(n−1)/2), so Gₙ = a₁ r^((n−1)/2): geometric with ratio √r, sum a₁/(1 − √r) (choice 1).

The answer is a formula; the solver evaluates it at a₁ = 3, r = 1/4 (sum 6). ``check`` takes the geometric means of
actual products (through logs) and adds 3000 terms."""
import math

PARAMS = {'a1': 3, 'r': 0.25}
ANSWER = 6
TOL = 1e-6
VARIANTS = [{'a1': 1, 'r': 0.81}, {'a1': 2, 'r': 0.5}, {'a1': 5, 'r': 0.04}]


def solve(a1=3, r=0.25):
    return a1 / (1 - math.sqrt(r))


def check(a1=3, r=0.25):
    total, logprod = 0.0, 0.0
    for n in range(1, 3001):
        logprod += math.log(a1) + (n - 1) * math.log(r)        # log aₙ
        total += math.exp(logprod / n)
    return total
