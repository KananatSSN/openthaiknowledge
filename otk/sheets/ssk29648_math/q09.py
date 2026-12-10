"""ข้อ 1.9 — day 1 is 20 problems and day 2 is 2/5 of 120 = 48, so day 1 is 28 fewer (statement 1 false); 72 remain (statement 2 true):
option 3.

The answer is the option. ``check`` counts problem by problem."""

from fractions import Fraction

PARAMS = {'n': 140, 'f1': (1, 7), 'f2': (2, 5)}
ANSWER = 3
VARIANTS = [{'f2': (1, 5)}, {'n': 210}, {'f1': (2, 7)}]


def solve(n=140, f1=(1, 7), f2=(2, 5)):
    d1 = Fraction(n * f1[0], f1[1])
    d2 = (n - d1) * Fraction(*f2)
    s1, s2 = d1 - d2 == 28, n - d1 - d2 == 72
    return {(True, True): 1, (True, False): 2, (False, True): 3, (False, False): 4}[(s1, s2)]


def check(n=140, f1=(1, 7), f2=(2, 5)):
    done = [False] * n
    d1 = n * f1[0] // f1[1]
    for i in range(d1):
        done[i] = True
    d2 = (n - d1) * f2[0] // f2[1]
    for i in range(d1, d1 + d2):
        done[i] = True
    s1, s2 = d1 - d2 == 28, done.count(False) == 72
    return {(True, True): 1, (True, False): 2, (False, True): 3, (False, False): 4}[(s1, s2)]
