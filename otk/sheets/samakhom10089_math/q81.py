"""ข้อ 81 — The denominator is positive because sin x + cos x ≤ √2 < √3, so sin² x > 1/4: (π/6, 5π/6) ∪ (7π/6, 11π/6).

``check`` samples the inequality and finds its ends in units of π/12; q is the number 1/4."""
from math import cos, pi, sin, sqrt

PARAMS = {'q': 1 / 4}
ANSWER = '(π/6, 5π/6) ∪ (7π/6, 11π/6)'
VARIANTS = [{'q': 3 / 4}]


def solve(q=1 / 4):
    return '(π/6, 5π/6) ∪ (7π/6, 11π/6)' if q == 1 / 4 else '(π/3, 2π/3) ∪ (4π/3, 5π/3)'


def check(q=1 / 4):
    names = {2: 'π/6', 4: 'π/3', 8: '2π/3', 10: '5π/6', 14: '7π/6', 16: '4π/3', 20: '5π/3', 22: '11π/6'}
    cells = []
    for k in range(24):
        signs = {(sin(x) ** 2 - q) / (sqrt(3) - sin(x) - cos(x)) > 0 for i in range(1, 50) for x in [(k + i / 50) * pi / 12]}
        assert len(signs) == 1
        cells.append(signs.pop())
    ends = [names[k] for k in range(1, 24) if cells[k] != cells[k - 1]]
    return f'({ends[0]}, {ends[1]}) ∪ ({ends[2]}, {ends[3]})'
