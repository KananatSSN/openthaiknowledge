"""ข้อ 27 — (x + 2)² = x(x + 16) gives x = 1/3 and ratio 7: a₁₀ = 9 log 7 − log 3 and S₁₀ = 5(9 log 7 − 2 log 3).

``check`` adds the logs term by term and compares with the four options."""
from fractions import Fraction as F
from math import log10

PARAMS = {'second': 2, 'third': 16}
ANSWER = '4'
VARIANTS = [{'second': 1, 'third': F(23, 5)}]


def solve(second=2, third=16):
    x = F(second * second) / (third - 2 * second)
    r = (x + second) / x
    a10, s10 = x * r ** 9, x ** 10 * r ** 45
    tens, sums = (F(5 ** 9, 3 ** 8), F(7 ** 9, 3)), (F(5 ** 9, 3 ** 7) ** 5, F(7 ** 9, 9) ** 5)
    return ', '.join(str(2 * i + j + 1) for i in range(2) for j in range(2) if a10 == tens[i] and s10 == sums[j]) or 'ไม่มี'


def check(second=2, third=16):
    x = next(F(p, q) for q in range(1, 40) for p in range(1, 200) if (F(p, q) + second) ** 2 == F(p, q) * (F(p, q) + third))
    step = log10((x + second) / x)
    terms = [log10(x) + k * step for k in range(10)]
    ten = (9 * log10(5) - 8 * log10(3), 9 * log10(7) - log10(3))
    total = (5 * (9 * log10(5) - 7 * log10(3)), 5 * (9 * log10(7) - 2 * log10(3)))
    return ', '.join(str(2 * i + j + 1) for i in range(2) for j in range(2)
                     if abs(terms[9] - ten[i]) < 1e-9 and abs(sum(terms) - total[j]) < 1e-9) or 'ไม่มี'
