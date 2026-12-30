"""ข้อ 10 — Red weighs as much as pink, so blue is the odd one and lighter. The answer is the option number.

``check`` tries every odd ball; h is the heavier side of the first scale, r red, b blue, y yellow, g green, p pink."""
from itertools import product

PARAMS = {'h': 'yg', 'o': 'rbygp'}
ANSWER = 2
VARIANTS = [{'h': 'yg', 'o': 'brygp'}]


def solve(h='yg', o='rbygp'):
    light = [x for x in 'rbyg' if x not in h and x != 'r']
    return o.index(light[0]) + 1


def check(h='yg', o='rbygp'):
    found = set()
    for odd, w in product('rbygp', (1, 3)):
        weight = dict.fromkeys('rbygp', 2)
        weight[odd] = w
        other = [x for x in 'rbyg' if x not in h]
        if weight['p'] == weight['r'] and sum(weight[x] for x in h) > sum(weight[x] for x in other) and w == 1:
            found.add(odd)
    return o.index(found.pop()) + 1 if len(found) == 1 else None

