"""ข้อ 23 — the product is a multiple of 10 when a 5 and an even number appear: 1 − (8/9)³ − (5/9)³ + (4/9)³ = 156/729 = 52/243.

The answer is the probability for draws from 1 to n (n ≥ 5). ``check`` lists all draws."""

from fractions import Fraction

PARAMS = {'n': 9, 'draws': 3}
ANSWER = 0.2139917695473251
VARIANTS = [{'n': 10}, {'draws': 2}, {'n': 6, 'draws': 4}]
NOTE = 'n // 5 counts the multiples of 5 and n // 10 those also even.'


def solve(n=9, draws=3):
    fives = n // 5
    evens = n // 2
    both = n // 10
    no5 = Fraction(n - fives, n) ** draws
    noE = Fraction(n - evens, n) ** draws
    neither = Fraction(n - fives - evens + both, n) ** draws
    v = 1 - no5 - noE + neither
    return int(v) if v.denominator == 1 else float(v)


def check(n=9, draws=3):
    from itertools import product
    tot = good = 0
    for t in product(range(1, n + 1), repeat=draws):
        tot += 1
        p = 1
        for x in t:
            p *= x
        good += p % 10 == 0
    v = Fraction(good, tot)
    return int(v) if v.denominator == 1 else float(v)
