"""ข้อ 24 — the complement is red, then blue, then not yellow: (3/N)(2/(N − 1))(3/(N − 2)) = 1/55, so N(N − 1)(N − 2) = 990, N = 11
and 6 yellow.

The answer is the number of yellow marbles. ``check`` lists ordered draws of labelled marbles."""

from fractions import Fraction

PARAMS = {'red': 3, 'blue': 2, 'prob': (54, 55)}
ANSWER = 6
VARIANTS = [{'prob': (32, 35)}, {'prob': (53, 56)}, {'prob': (39, 40)}]


def solve(red=3, blue=2, prob=(54, 55)):
    for y in range(0, 200):
        N = red + blue + y
        q = Fraction(red, N) * Fraction(blue, N - 1) * Fraction(red - 1 + blue - 1, N - 2)
        if 1 - q == Fraction(*prob):
            return y
    return None


def check(red=3, blue=2, prob=(54, 55)):
    from itertools import permutations
    for y in range(0, 20):
        balls = "r" * red + "b" * blue + "y" * y
        draws = list(permutations(range(len(balls)), 3))
        good = sum(1 for d in draws if balls[d[0]] != "r" or balls[d[1]] != "b" or balls[d[2]] == "y")
        if Fraction(good, len(draws)) == Fraction(*prob):
            return y
    return None
