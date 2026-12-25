"""ข้อ 27 — ก fails for opposite directions or |a⃗| < |b⃗|. ข: 2a⃗·b⃗ = 0. ค: |a⃗|² − |b⃗|² = 0. So ข and ค.

``first`` is the condition in ก: 'parallel', or 'longer' for the same direction with |a⃗| ≥ |b⃗|. With ``squares`` = False, ข
is about |a⃗ + b⃗| = |a⃗| + |b⃗|. ``check`` tests small whole vectors."""
import math
from itertools import product

PARAMS = {'first': 'parallel', 'squares': True}
ANSWER = 'ขค'
VARIANTS = [{'first': 'longer'}, {'squares': False}, {'first': 'longer', 'squares': False}]


def solve(first, squares):
    return ('ก' if first == 'longer' else '') + ('ข' if squares else '') + 'ค'


def check(first, squares):
    vectors = [v for v in product(range(-3, 4), repeat=2) if v != (0, 0)]
    ok = [True] * 3
    size = lambda v: math.hypot(*v)
    for a, b in product(vectors, repeat=2):
        dot, cross = a[0] * b[0] + a[1] * b[1], a[0] * b[1] - a[1] * b[0]
        plus, minus = (a[0] + b[0], a[1] + b[1]), (a[0] - b[0], a[1] - b[1])
        if cross == 0 and (first == 'parallel' or (dot > 0 and size(a) >= size(b))):
            ok[0] &= abs(size(minus) - size(a) + size(b)) < 1e-9
        p = 2 if squares else 1
        if abs(size(plus) ** p - size(a) ** p - size(b) ** p) < 1e-9:
            ok[1] &= dot == 0
        if plus[0] * minus[0] + plus[1] * minus[1] == 0:
            ok[2] &= abs(size(a) - size(b)) < 1e-9
    return ''.join(n for n, t in zip('กขค', ok) if t) or 'ไม่มี'
