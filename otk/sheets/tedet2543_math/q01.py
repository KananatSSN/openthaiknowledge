"""ข้อ 1 — a + b = 11 and 11 + b = 10a.

``check`` tries all digits; m is how often the second number bba is added."""
from itertools import permutations

PARAMS = {'m': 1}
ANSWER = 291
VARIANTS = [{'m': 3}]


def solve(m=1):
    # b(1 + 110m) + ma = 1001c
    for c in range(1, 10):
        b, rest = divmod(1001 * c, 1 + 110 * m)
        if rest % m == 0 and 0 < rest // m < 10 and b < 10:
            return 100 * (rest // m) + 10 * b + c
    return None


def check(m=1):
    out = []
    for a, b, c in permutations(range(10), 3):
        if a and b and c and int(f'{a}{b}{b}') + m * int(f'{b}{b}{a}') == int(f'{c}{a}{b}{c}'):
            out.append(int(f'{a}{b}{c}'))
    return out[0] if len(out) == 1 else None

