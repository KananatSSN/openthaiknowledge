"""ข้อ 4 — ก: 4 is divisible by 2 and 2 by 1, but 4 is not divisible by 3. ข: w = mx and y = nz give wy = mn·xz. Only ข.

``first`` is what y and z are joined into in ก ('+' or 'gcd') and ``second`` joins the pairs in ข ('*' or '+'). ``check``
tries all numbers up to 12."""
from itertools import product
from math import gcd

PARAMS = {'first': '+', 'second': '*'}
ANSWER = 'ข'
VARIANTS = [{'first': 'gcd'}, {'second': '+'}, {'first': 'gcd', 'second': '+'}]


def solve(first, second):
    return ('ก' if first == 'gcd' else '') + ('ข' if second == '*' else '') or 'ไม่มี'


def check(first, second):
    R = range(1, 13)
    one = all(x % (y + z if first == '+' else gcd(y, z)) == 0
              for x, y, z in product(R, repeat=3) if x % y == 0 == y % z)
    pairs = [(w, x) for w in R for x in R if w % x == 0]
    two = all((w * y) % (x * z) == 0 if second == '*' else (w + y) % (x + z) == 0 for w, x in pairs for y, z in pairs)
    return ('ก' if one else '') + ('ข' if two else '') or 'ไม่มี'
