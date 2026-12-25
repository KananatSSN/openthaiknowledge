"""ข้อ 5 — f(f(x)) = x, so odd steps give (x + 1)/(x − 1) and even steps x: the sum is (x² + 1)/(x − 1), choice 2.

``steps`` are the 2553 and 2010. The answer lists the choices that agree. ``check`` applies f step by step."""
from fractions import Fraction

PARAMS = {'steps': (2553, 2010)}
ANSWER = (2,)
VARIANTS = [{'steps': (2, 4)}, {'steps': (1, 2)}, {'steps': (3, 5)}]
CHOICES = (lambda x: (x - 1) / (x + 1), lambda x: (x * x + 1) / (x - 1), lambda x: (x * x + 1) / (2 * x),
           lambda x: (1 + 2 * x - x * x) / (x - 1))
POINTS = (Fraction(3), Fraction(5, 2), Fraction(-7, 3))


def match(total):
    return tuple(i for i, f in enumerate(CHOICES, 1) if all(f(x) == total(x) for x in POINTS))


def solve(steps):
    return match(lambda x: sum((x + 1) / (x - 1) if n % 2 else x for n in steps))


def check(steps):
    def run(x, n):
        for _ in range(n):
            x = (x + 1) / (x - 1)
        return x
    return match(lambda x: sum(run(x, n) for n in steps))
