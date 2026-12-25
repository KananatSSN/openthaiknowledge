"""ข้อ 29 — one maths and one Thai: 6 · 20 = 120; three of them in all: (3·2 + 3·1) · 60 = 540. Total 660.

m and t are the numbers of different maths and Thai books, ``cap`` the most of them together, on a shelf of ``size``;
there are enough identical English books. ``check`` lists every row."""
from itertools import product
from math import comb, factorial

PARAMS = {'m': 3, 't': 2, 'cap': 3, 'size': 5}
ANSWER = 660
VARIANTS = [{'t': 3}, {'cap': 4}, {'m': 4, 'size': 4, 'cap': 2}]


def solve(m, t, cap, size):
    return sum(comb(m, i) * comb(t, j) * factorial(size) // factorial(size - i - j)
               for i in range(1, m + 1) for j in range(1, t + 1) if i + j <= min(cap, size - 1))


def check(m, t, cap, size):
    total = 0
    for row in product(range(m + t + 1), repeat=size):   # 0 is an English book
        named = [b for b in row if b]
        if len(set(named)) == len(named) and len(named) <= cap and len(named) < size:
            total += any(b <= m for b in named) and any(b > m for b in named)
    return total
