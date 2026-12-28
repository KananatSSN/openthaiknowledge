"""ข้อ 12 — (0.1)ⁿ = (10⁻¹)ⁿ = 10⁻ⁿ; powers of 2 are positive, (2/3)ⁿ = (3/2)⁻ⁿ and 2⁶ⁿ = 64ⁿ.

The answer lists what holds for every integer n in [−N, N]. ``solve`` compares at n = N only."""
from fractions import Fraction

PARAMS = {'N': 4}
ANSWER = 'ข'
VARIANTS = [{'N': 2}, {'N': 6}, {'N': 9}]


def rules(n):
    two, tenth, third = Fraction(2), Fraction(1, 10), Fraction(2, 3)
    return {'ก': two ** -n < 0, 'ข': tenth ** n == Fraction(10) ** -n, 'ค': third ** n < (1 / third) ** -n,
            'ง': two ** (6 * n) == Fraction(8) ** n}


def solve(N=4):
    return ', '.join(k for k, t in rules(N).items() if t)


def check(N=4):
    rows = [rules(n) for n in range(-N, N + 1)]
    return ', '.join(k for k in 'กขคง' if all(r[k] for r in rows))
