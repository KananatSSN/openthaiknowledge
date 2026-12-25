"""ข้อ 15 — ก: 1/1 < 3/2 but (1 + 2)/1 = 3 > 5/2. ข: with a ≥ b the fraction does not grow. Both are wrong.

``same`` adds the condition b = d to ก and ``proper`` adds a < b to ข. ``check`` tries all numbers up to 6."""
from itertools import product

PARAMS = {'same': False, 'proper': False}
ANSWER = 'ไม่มี'
VARIANTS = [{'same': True}, {'proper': True}, {'same': True, 'proper': True}]


def solve(same, proper):
    return ('ก' if same else '') + ('ข' if proper else '') or 'ไม่มี'


def check(same, proper):
    R = range(1, 7)
    one = all((a + x) * d < (c + x) * b for a, b, c, d, x in product(R, repeat=5)
              if a * d < c * b and (b == d or not same))
    two = all(a * (b + x) < (a + x) * b for a, b, x in product(R, repeat=3) if a < b or not proper)
    return ('ก' if one else '') + ('ข' if two else '') or 'ไม่มี'
