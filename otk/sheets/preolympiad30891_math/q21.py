"""ข้อ 21 — √5, √10, √15 and √20 are all irrational; √9 = 3, π⁰ = 1 and terminating decimals are rational.

``roots`` are the numbers under the roots in option ข. ``check`` looks for a fraction whose square is
the number."""
import math

PARAMS = {'roots': (5, 10, 15, 20)}
ANSWER = 'ข'
VARIANTS = [{'roots': (2, 6, 8, 12)}, {'roots': (4, 5, 6, 7)}, {'roots': (11, 13, 17, 25)}]


def solve(roots=(5, 10, 15, 20)):
    def irrational(n):
        return math.isqrt(n) ** 2 != n

    options = {'ก': all(map(irrational, (3, 5, 7, 9))), 'ข': all(map(irrational, roots)),
               'ค': False, 'ง': False}           # π⁰ = 1; 1.11 = 111/100
    return ', '.join(k for k, t in options.items() if t) or 'ไม่มี'


def check(roots=(5, 10, 15, 20)):
    def rational(n):
        return any(p * p == n * q * q for q in range(1, 40) for p in range(1, 40 * 6))

    out = [k for k, row in (('ก', (3, 5, 7, 9)), ('ข', roots)) if not any(map(rational, row))]
    return ', '.join(out) or 'ไม่มี'
