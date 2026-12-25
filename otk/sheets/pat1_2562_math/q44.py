"""ข้อ 44 — yellow is 50% of N; 0.5N + 20 = 0.6(N + 20) gives N = 80, so 30% of 80 = 24 red balls.

Percentages: ``red``, ``green``, and yellow ``after`` adding ``more`` yellow balls. ``check`` tries N = 1, 2, …"""
from fractions import Fraction

PARAMS = {'red': 30, 'green': 20, 'more': 20, 'after': 60}
ANSWER = 24
VARIANTS = [{'more': 30}, {'after': 75}, {'red': 40, 'green': 30, 'after': 50}]


def solve(red, green, more, after):
    yellow = 100 - red - green
    N = Fraction(more * (100 - after), after - yellow)
    return N * red / 100


def check(red, green, more, after):
    for N in range(1, 2001):
        r, g = Fraction(red * N, 100), Fraction(green * N, 100)
        y = N - r - g + more
        if r.denominator == g.denominator == 1 and y * 100 == after * (N + more):
            return r
    return None
