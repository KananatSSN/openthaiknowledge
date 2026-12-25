"""ข้อ 4 — ก fails for 1 > −1, 1 > −2; in ข, a is the farther from c, so |a − c| > |b − c|; ค fails for 0.4^0.1 > 0.5^5.
All three are wrong.

The switches change the stem: ``positive`` limits ก to positive numbers, ``turn`` reverses the sign in ข and ``base`` is
the lower bound of a in ค. ``check`` searches a grid."""
from itertools import product

PARAMS = {'positive': False, 'turn': False, 'base': 0}
ANSWER = 'ไม่มี'
VARIANTS = [{'positive': True}, {'turn': True}, {'base': 1}, {'positive': True, 'turn': True, 'base': 1}]


def solve(positive, turn, base):
    return ('ก' if positive else '') + ('ข' if turn else '') + ('ค' if base >= 1 else '') or 'ไม่มี'


def check(positive, turn, base):
    first = all(a * c > b * d for a, b, c, d in product(range(-3, 4), repeat=4)
                if a > b and c > d and (not positive or min(b, d) > 0))
    second = all((abs(a - c) > abs(b - c)) == turn for a in range(-9, 0) for b in range(a + 1, 0) for c in range(b + 1, 0))
    steps = [0.1, 0.4, 0.5, 1, 2, 5]
    third = all((base + a) ** c < (base + b) ** d for a, b, c, d in product(steps, repeat=4) if a < b and c < d)
    return ''.join(n for n, t in zip('กขค', (first, second, third)) if t) or 'ไม่มี'
