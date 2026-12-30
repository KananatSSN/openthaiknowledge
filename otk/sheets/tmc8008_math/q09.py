"""ข้อ 9 — Either all three are odd or exactly one is: 1, 1, 1 refutes statement 3 and 1, 2, 2 refutes 1 and 2.

The answer is the option letter; ``check`` tries numbers up to 6; r is the remainder of the sum when divided by 2 and third the one claimed in statement 3."""
from itertools import product

PARAMS = {'r': 1, 'third': 1}
ANSWER = 'E'
VARIANTS = [{'r': 1, 'third': 0}]


def solve(r=1, third=1):
    good = [True] * 3
    for t, m, c in product((0, 1), repeat=3):
        if (t + m + c) % 2 == r:
            for i, v in enumerate((t * m * c, t * m + m * c + c * t, (t + m) * (m + c) * (c + t))):
                good[i] &= v % 2 == (third if i == 2 else 1)
    return 'D' if sum(good) > 1 else 'ABC'[good.index(True)] if any(good) else 'E'


def check(r=1, third=1):
    sums = [v for v in product(range(1, 7), repeat=3) if sum(v) % 2 == r]
    good = [all(t * m * c % 2 for t, m, c in sums), all((t * m + m * c + c * t) % 2 for t, m, c in sums),
            all((t + m) * (m + c) * (c + t) % 2 == third for t, m, c in sums)]
    return 'D' if sum(good) > 1 else 'ABC'[good.index(True)] if any(good) else 'E'

