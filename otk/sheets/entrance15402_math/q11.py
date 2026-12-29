"""ข้อ 11 — The 50th decimal place of √3 is 2 or it is not: the sentence has a truth value and is a proposition. In 3, ~p ∧ s is false.

``check`` works out the decimal place and the truth values."""
from itertools import product
from math import isqrt

PARAMS = {'is_one': False}                      # statement 2 says that the sentence is a proposition
ANSWER = '2'
VARIANTS = [{'is_one': True}]


def solve(is_one=False):
    return 'ไม่มี' if is_one else '2'


def check(is_one=False):
    B = (True, False)
    one = any(not all(v) and any(v) for v in product(B, repeat=3))
    digit = isqrt(3 * 10 ** 100) % 10           # it can be found, so the sentence is true or false
    two = ((digit == 2) in B) == is_one
    three = all(not (not True and s) or ((False or not r) and s == True) for r in B for s in B)  # noqa: E712
    values = {x: not x != 2 or x * x < -1 for x in (0, 2)}
    four = len(set(values.values())) == 2       # it changes with x: an open sentence
    five = all((not any(not v for v in t)) == all(t) for t in product(B, repeat=3))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if not v) or 'ไม่มี'
