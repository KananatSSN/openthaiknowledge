"""ข้อ 18 — n(n + 3)/2 runs 2, 5, 9, 14, 20, 27, …: only 27 is there.

The answer lists the options in the sequence. ``check`` solves n² + 3n = 2v."""
import math

PARAMS = {'options': (10, 15, 21, 25, 27), 'last': 20}
ANSWER = '27'
VARIANTS = [{'options': (9, 20, 21)}, {'last': 5}, {'options': (54, 65, 70)}]


def solve(options=(10, 15, 21, 25, 27), last=20):
    terms = {n * (n + 3) // 2 for n in range(1, last + 1)}
    return ', '.join(str(v) for v in options if v in terms) or 'ไม่มี'


def check(options=(10, 15, 21, 25, 27), last=20):
    out = []
    for v in options:
        r = math.isqrt(9 + 8 * v)
        if r * r == 9 + 8 * v and (r - 3) % 2 == 0 and 1 <= (r - 3) // 2 <= last:
            out.append(str(v))
    return ', '.join(out) or 'ไม่มี'
