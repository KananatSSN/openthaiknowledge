"""ข้อ 37 — the even sum less the odd sum is 25d = 0, so every term is 1275/25 = 51, but a₁₀₀ is given as 200. The item contradicts
itself and the key prints "-": no answer.

``odd`` and ``even`` are the two sums. ``check`` looks for a₁ and d that meet all three conditions."""
from fractions import Fraction

PARAMS = {'odd': 1275, 'even': 1275, 'a100': 200}
ANSWER = 'ไม่มีคำตอบ'
VARIANTS = [{'a100': 51}, {'even': 1300, 'a100': 126}, {'even': 1300}]


def solve(odd, even, a100):
    d = Fraction(even - odd, 25)
    a1 = Fraction(odd, 25) - 24 * d
    if a1 + 99 * d != a100:
        return 'ไม่มีคำตอบ'
    return 25 * (2 * a1 + 149 * d)


def check(odd, even, a100):
    for k in range(-200, 201):
        d = Fraction(k, 25)
        terms = [a100 + (n - 100) * d for n in range(1, 101)]
        if sum(terms[0:50:2]) == odd and sum(terms[1:50:2]) == even:
            return sum(terms[50:])
    return 'ไม่มีคำตอบ'
