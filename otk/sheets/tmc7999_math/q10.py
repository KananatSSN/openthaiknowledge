"""ข้อ 10 — With 0 at the end there are 3!/2! = 3 numbers, with 2 at the end 3! − 2! = 4: 7.

``check`` lists the numbers; digits are the four digits."""
from itertools import permutations
from math import factorial

PARAMS = {'digits': (2, 0, 2, 1)}
ANSWER = 7
VARIANTS = [{'digits': (2, 0, 1, 1)}]


def solve(digits=(2, 0, 2, 1)):
    def ways(rest):
        n = factorial(len(rest))
        for d in set(rest):
            n //= factorial(rest.count(d))
        return n
    total = 0
    for end in {d for d in digits if d % 2 == 0}:
        rest = list(digits)
        rest.remove(end)
        total += ways(rest)
        if 0 in rest:
            rest.remove(0)
            total -= ways(rest)
    return total


def check(digits=(2, 0, 2, 1)):
    numbers = {int(''.join(map(str, p))) for p in permutations(digits)}
    return sum(n > 999 and n % 2 == 0 for n in numbers)

