"""ข้อ 9 — a base below 1 with a negative exponent exceeds 1 (ก true); 0.2ˣ falls, so ข is true;
log₅ 0.1 < 0 < log₀.₂ 0.1, so ค is false.

``a`` is 0.6, ``b`` is 0.2 (and 5 = 1/b) and ``x`` is 0.1. ``solve`` uses only which side of 1 each lies;
``check`` computes values."""
import math

PARAMS = {'a': 0.6, 'b': 0.2, 'x': 0.1}
ANSWER = 'กข'
VARIANTS = [{'a': 1.2}, {'b': 5}, {'x': 3}, {'a': 2, 'b': 4, 'x': 7}]


def solve(a, b, x):
    return ('ก' if a < 1 else '') + ('ข' if b < 1 else '') + ('ค' if (x > 1) == (b < 1) else '')


def check(a, b, x):
    first = a ** (-2 / 3) > 1
    pts = [k / 4 for k in range(-12, 13)]
    second = all(p < q for p in pts for q in pts if b ** p > b ** q)
    third = math.log(x) / math.log(1 / b) > math.log(x) / math.log(b)
    return ''.join(n for n, t in zip('กขค', (first, second, third)) if t)
