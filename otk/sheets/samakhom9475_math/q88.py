"""ข้อ 88 — (2 sin x − 1)(2 cos x + 1) > 0: (π/6, 2π/3) ∪ (5π/6, 4π/3).

``check`` finds the ends in steps of π/12 from samples; s is the factor of sin x, with the terms rebuilt from the product."""
from math import cos, pi, sin

PARAMS = {'s': 1}
ANSWER = '(π/6, 2π/3) ∪ (5π/6, 4π/3)'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '(π/6, 2π/3) ∪ (5π/6, 4π/3)' if s == 1 else '(2π/3, 7π/6) ∪ (4π/3, 11π/6)'


def check(s=1):
    names = {2: 'π/6', 8: '2π/3', 10: '5π/6', 14: '7π/6', 16: '4π/3', 22: '11π/6'}
    cells = []
    for k in range(24):
        signs = {2 * s * sin(2 * x) - 1 > 2 * cos(x) - 2 * s * sin(x) for i in range(1, 40) for x in [(k + i / 40) * pi / 12]}
        assert len(signs) == 1
        cells.append(signs.pop())
    ends = [names[k] for k in range(1, 24) if cells[k] != cells[k - 1]]
    assert len(ends) == 4 and not cells[0]
    return f'({ends[0]}, {ends[1]}) ∪ ({ends[2]}, {ends[3]})'
