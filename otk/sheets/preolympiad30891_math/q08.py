"""ข้อ 8 — Common multiples go on for ever, so there is a least one but no greatest; most are not the LCM.

The answer lists the true statements, tested on the sample a, b. ``check`` lists common multiples up to
two bounds: a greatest one or a finite count would not change with the bound."""
import math

PARAMS = {'a': 4, 'b': 6}
ANSWER = 'ค'
VARIANTS = [{'a': 5, 'b': 7}, {'a': 8, 'b': 8}, {'a': 9, 'b': 12}]


def solve(a=4, b=6):
    m = math.lcm(a, b)
    another = 2 * m                              # also a common multiple, and 3m, 4m, …
    truth = {'ก': False, 'ข': another == m, 'ค': m > 0, 'ง': False}
    return ', '.join(k for k, t in truth.items() if t)


def check(a=4, b=6):
    lists = [[n for n in range(1, top) if n % a == n % b == 0] for top in (1000, 3000)]
    truth = {'ก': len(lists[0]) == len(lists[1]), 'ข': len(lists[1]) == 1,
             'ค': lists[0][0] == lists[1][0], 'ง': lists[0][-1] == lists[1][-1]}
    return ', '.join(k for k, t in truth.items() if t)
