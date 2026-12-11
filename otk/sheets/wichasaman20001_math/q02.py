"""ข้อ 2 — n − 2 must be a multiple of ค.ร.น.(18, 24) = 72, so the least n > 2 is 74, in [73, 77].

The answer is the option interval [lo, hi] holding n. ``check`` searches n upward."""

import math

OPTIONS = ((73, 77), (78, 82), (83, 87), (88, 92), (93, 97))
PARAMS = {'p': 18, 'q': 24, 'r': 2}
ANSWER = (73, 77)
VARIANTS = [{'p': 20, 'q': 30, 'r': 15}, {'p': 15, 'q': 25, 'r': 4}, {'p': 9, 'q': 10, 'r': 2}]


def _pick(n):
    hits = [o for o in OPTIONS if o[0] <= n <= o[1]]
    return hits[0] if len(hits) == 1 else None


def solve(p=18, q=24, r=2):
    return _pick(math.lcm(p, q) + r)


def check(p=18, q=24, r=2):
    n = r + 1
    while not (n % p == r and n % q == r):
        n += 1
    return _pick(n)
