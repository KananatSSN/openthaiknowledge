"""ข้อ 36 — each cup holds (1/3)(22/7)(9)(14) = 132 cm³; 5000/132 ≈ 37.9, so 38 cups are needed (option 3).

The answer is the number of cups to hold all of L litres. ``check`` fills cups one by one."""

from fractions import Fraction

PARAMS = {'h': 14, 'r': 3, 'L': 5, 'pi': '22/7'}
ANSWER = 38
VARIANTS = [{'L': 3}, {'r': 4}, {'h': 7, 'r': 2, 'L': 2}]
NOTE = 'Counts the cups needed for all the ice cream, the last one partly filled.'


def solve(h=14, r=3, L=5, pi='22/7'):
    import math
    cup = Fraction(pi) * r * r * h / 3
    return math.ceil(Fraction(1000 * L) / cup)


def check(h=14, r=3, L=5, pi='22/7'):
    cup = float(Fraction(pi)) * r * r * h / 3
    left, n = 1000.0 * L, 0
    while left > 1e-9:
        left -= cup
        n += 1
    return n
