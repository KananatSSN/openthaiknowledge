"""ข้อ 24 — ±I, and the matrices with a + d = 0 and a² + bc = 1, of which there are 3·4 = 12: 14.

``n`` is the prime 3. ``check`` squares all matrices."""
from itertools import product

PARAMS = {'n': 3}
ANSWER = 14
VARIANTS = [{'n': 2}, {'n': 5}, {'n': 7}]


def solve(n):
    # for n = 2, I = −I also has a + d = 0 and is counted already
    return n * (n + 1) + 2 if n > 2 else 4


def check(n):
    return sum((a * a + b * c) % n == 1 and (d * d + b * c) % n == 1 and b * (a + d) % n == 0 and c * (a + d) % n == 0
               for a, b, c, d in product(range(n), repeat=4))
