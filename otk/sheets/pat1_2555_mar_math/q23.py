"""ข้อ 23 — sorted: 3, 5, 6, 6, 6, 7, 7, 8, 9, 10 and 1, 5, 6, 6, 7, 7, 8, 9, 12, 15. Group 1 varies less, so ก is wrong. Q₁ = 5.75, Q₃ = 8.25 give
2.5/14 = 5/28 for group 1, and 5.75, 9.75 give 4/15.5 for group 2, so ข is wrong.

``claim`` are the two coefficients of ข. The answer is (ก, ข). ``check`` compares by the s.d. as well as the coefficient."""
from fractions import Fraction

PARAMS = {'one': (7, 6, 5, 8, 3, 6, 9, 7, 6, 10), 'two': (6, 9, 15, 12, 1, 8, 7, 7, 5, 6),
          'claim': (Fraction(5, 14), Fraction(3, 14))}
ANSWER = (False, False)
VARIANTS = [{'claim': (Fraction(5, 28), Fraction(8, 31))}, {'one': (1, 2, 3, 20, 25, 30, 4, 5, 6, 40)},
            {'one': (6, 9, 15, 12, 1, 8, 7, 7, 5, 6), 'two': (7, 6, 5, 8, 3, 6, 9, 7, 6, 10),
             'claim': (Fraction(8, 31), Fraction(5, 28))}]


def quarter(data, k):
    data = sorted(data)
    place = Fraction(k * (len(data) + 1), 4)
    i = int(place)
    return data[i - 1] + (place - i) * (data[i] - data[i - 1])


def solve(one, two, claim):
    c = [(quarter(d, 3) - quarter(d, 1)) / (quarter(d, 3) + quarter(d, 1)) for d in (one, two)]
    return c[0] > c[1], tuple(c) == tuple(claim)


def check(one, two, claim):
    def spread(d):                                        # the coefficient of variation, squared
        m = Fraction(sum(d), len(d))
        return sum((v - m) ** 2 for v in d) / len(d) / m ** 2
    ok = True
    for d, c in zip((one, two), claim):
        s = sorted(d)                                     # ten values: places 2.75 and 8.25
        q1, q3 = Fraction(s[1] + 3 * s[2], 4), Fraction(3 * s[7] + s[8], 4)
        ok &= q3 - q1 == c * (q3 + q1)
    return spread(one) > spread(two), ok
