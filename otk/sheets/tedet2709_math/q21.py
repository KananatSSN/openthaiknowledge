"""ข้อ 21 — 36 numbers end in 2 and 18 in 5; those ending in 0 count on both sides.

``check`` writes all numbers; s holds the digits."""
from itertools import permutations
from math import factorial, prod

PARAMS = {'s': '202503'}
ANSWER = 18
VARIANTS = [{'s': '202553'}]


def solve(s='202503'):
    def ending(d):                            # how many of the numbers end in d
        if d not in s:
            return 0
        rest = s.replace(d, '', 1)
        ways = lambda t: factorial(len(t)) // prod(factorial(t.count(x)) for x in set(t))
        return ways(rest) - (ways(rest.replace('0', '', 1)) if '0' in rest else 0)
    return ending('2') - ending('5')


def check(s='202503'):
    numbers = {int(''.join(p)) for p in permutations(s) if p[0] != '0'}
    return sum(x % 2 == 0 for x in numbers) - sum(x % 5 == 0 for x in numbers)

