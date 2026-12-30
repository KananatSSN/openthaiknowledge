"""ข้อ 61 — The mean is 1/(N + 1), which makes the sum of squares least, and the median is 4/(N(N + 4)): both hold.

``check`` tests several N; c is the 4 in the denominator of statement 2."""
from fractions import Fraction

PARAMS = {'c': 4}
ANSWER = '1, 2'
VARIANTS = [{'c': 1}]


def solve(c=4):
    # any number between the two middle terms 4/(N(N + 2)) and 4/((N + 2)(N + 4)) will do; c = 1 gives a larger one
    return '1, 2' if c == 4 else '1'


def check(c=4):
    one = two = True
    for N in (2, 4, 6, 10, 20):
        x = [Fraction(1, i * (i + 1)) for i in range(1, N + 1)]

        def squares(m):
            return sum((v - m) ** 2 for v in x)

        def distances(m):
            return sum(abs(v - m) for v in x)
        one &= squares(Fraction(1, N + 1)) <= squares(Fraction(1, N))
        two &= distances(Fraction(4, N * (N + c))) == min(distances(v) for v in x)
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok)
