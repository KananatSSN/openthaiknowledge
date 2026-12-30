"""ข้อ 12 — 5! + 1 = 11² and 7! + 1 = 71² are not prime; 3, 7 and 11! + 1 = 39916801 are. Two options refute the statement.

``check`` uses Fermat's test with several bases; numbers are the options."""
from math import factorial, isqrt

PARAMS = {'numbers': (2, 3, 5, 7, 11)}
ANSWER = (5, 7)
VARIANTS = [{'numbers': (2, 3, 13)}]


def solve(numbers=(2, 3, 5, 7, 11)):
    return tuple(n for n in numbers if any((factorial(n) + 1) % d == 0 for d in range(2, isqrt(factorial(n) + 1) + 1)))


def check(numbers=(2, 3, 5, 7, 11)):
    good = []
    for n in numbers:
        m = 1
        for k in range(2, n + 1):
            m *= k
        m += 1
        if any(pow(b, m - 1, m) != 1 for b in (2, 3, 5, 7, 11, 13) if b % m):
            good.append(n)
    return tuple(good)

