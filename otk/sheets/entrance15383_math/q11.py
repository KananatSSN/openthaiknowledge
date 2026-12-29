"""ข้อ 11 — p is false (0 is even), q true and r false (√2 + (−√2) = 0): both are false.

``check`` settles p, q and r by examples, then evaluates."""
from math import sqrt

PARAMS = {'both': 'any'}                        # 'positive': r speaks of √m + √n only
ANSWER = 'ไม่มี'
VARIANTS = [{'both': 'positive'}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(both='any'):
    r = both == 'positive'
    return _label(r, r)


def check(both='any'):
    p = 0 % 2 != 0 and 0 % 2 != 1
    nums = [k / 4 for k in range(-20, 21)]
    q = all(abs(a) <= abs(b) for a in nums for b in nums if a * a <= b * b)
    # a + b with a = s√m, b = t√n: rational only when the roots cancel
    signs = (1, -1) if both == 'any' else (1,)
    roots = [m for m in range(2, 20) if round(sqrt(m)) ** 2 != m]
    r = not any(s * s * m == t * t * n and s == -t for s in signs for t in signs for m in roots for n in roots)
    return _label((p and not q) or r, not (not p or q) or r)
