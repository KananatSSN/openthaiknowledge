"""ข้อ 14 — The sum is 1/a − 1/e = 4/(ae), so ae = 5 with e = a + 4: a = 1 or a = −5. Then −4 < 0, 5 · (−1) < 0 and the least value is −90:
all three.

``check`` tries all numbers; third is the value in statement 3."""
from fractions import Fraction

PARAMS = {'third': -90}
ANSWER = '1, 2, 3'
VARIANTS = [{'third': -60}]


def solve(third=-90):
    a = [n for n in range(-9, 10) if n * (n + 4) == 5]
    least = min(sum((n + k) * (n + k + 1) * (n + k + 2) for k in range(3)) for n in a)
    return ', '.join(k for k, ok in (('1', sum(a) < 0), ('2', (a[0] + 4) * (a[1] + 4) < 0), ('3', least == third)) if ok)


def check(third=-90):
    found = []
    for a in range(-200, 200):
        five = [a + k for k in range(5)]
        if 0 not in five and sum(Fraction(1, p * q) for p, q in zip(five, five[1:])) == Fraction(20, 25):
            found.append(five)
    a_sum, e_product, values = 0, 1, []
    for a, b, c, d, e in found:
        a_sum += a
        e_product *= e
        values.append(a * b * c + b * c * d + c * d * e)
    return ', '.join(k for k, ok in (('1', a_sum < 0), ('2', e_product < 0), ('3', min(values) == third)) if ok)

