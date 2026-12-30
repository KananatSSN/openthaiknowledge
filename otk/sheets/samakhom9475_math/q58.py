"""ข้อ 58 — det A = ±1 gives the first three; but I, −I, diag(1, −1), … all have A² = I, so option 4 is false.

``check`` lists the matrices with entries from −2 to 2; s is the number in A² = sI."""
from itertools import product

PARAMS = {'s': 1}
ANSWER = '4'
VARIANTS = [{'s': 4}]


def solve(s=1):
    # s = 4: det A = ±4, adj A = ±4A⁻¹
    return '4' if s == 1 else '2, 4'


def check(s=1):
    found = [(a, b, c, d) for a, b, c, d in product(range(-2, 3), repeat=4)
             if (a * a + b * c, a * b + b * d, c * a + d * c, c * b + d * d) == (s, 0, 0, s)]
    one = two = three = True
    for a, b, c, d in found:
        det = a * d - b * c
        one &= det != 0
        inverse, adj = [v / det for v in (d, -b, -c, a)], [d, -b, -c, a]
        two &= adj == inverse or adj == [-v for v in inverse]
        three &= det == d * a - (-c) * (-b)
    return ', '.join(k for k, ok in zip('1234', (one, two, three, len(found) == 2)) if not ok)
