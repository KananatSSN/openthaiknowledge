"""ข้อ 20 — P = 5, Q = 2, R = 9, S = 3: 25 and 92 − 59 = 33.

``check`` tries all digits; k is the order of the three signs."""
from itertools import permutations

PARAMS = {'k': 'PQS'}
ANSWER = 523
VARIANTS = [{'k': 'SQP'}]


def solve(k='PQS'):
    found = set()
    for p, u, r, s in permutations(range(10), 4):
        if p * p == 10 * u + p and u and p and 10 * r + u - (10 * p + r) == 11 * s and s:
            d = {'P': p, 'Q': u, 'R': r, 'S': s}
            found.add(sum(d[x] * 10 ** (2 - i) for i, x in enumerate(k)))
    return found.pop() if len(found) == 1 else None


def check(k='PQS'):
    for p, u in ((5, 2), (6, 3)):              # 25 and 36 are the only two-digit squares that end in their root
        for r in range(p, 10):
            gap = 9 * r + u - 10 * p
            if r != p and gap > 0 and gap % 11 == 0:
                return int(k.replace('P', str(p)).replace('Q', str(u)).replace('S', str(gap // 11)))
    return None

