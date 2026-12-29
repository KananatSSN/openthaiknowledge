"""ข้อ 53 — For a = −½: 1/a = −2, a³ = −1/8 and −a⁴ = −1/16, so 1/a < a³ < −a⁴.

The answer is the order at the sample a. ``check`` compares sizes: 1/|a| > |a|³ > |a|⁴."""
from fractions import Fraction

PARAMS = {'a': Fraction(-1, 2)}
ANSWER = '1/a < a³ < −a⁴'
VARIANTS = [{'a': Fraction(-1, 10)}, {'a': Fraction(-9, 10)}, {'a': Fraction(-2, 3)}]


def solve(a=Fraction(-1, 2)):
    return ' < '.join(name for _, name in sorted([(1 / a, '1/a'), (a ** 3, 'a³'), (-a ** 4, '−a⁴')]))


def check(a=Fraction(-1, 2)):
    t = float(-a)
    sizes = {'1/a': t ** -1, 'a³': t ** 3, '−a⁴': t ** 4}     # all three are negative
    return ' < '.join(sorted(sizes, key=sizes.get, reverse=True))
