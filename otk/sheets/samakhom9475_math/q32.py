"""ข้อ 32 — a³ − a = (a − 1)a(a + 1) is a multiple of 3, so P(a) always is: both statements hold.

``check`` tests many a; c is the constant 3."""
PARAMS = {'c': 3}
ANSWER = '1, 2'
VARIANTS = [{'c': 1}]


def solve(c=3):
    return '1, 2' if c % 3 == 0 else 'ไม่มี'


def check(c=3):
    hits = [(a ** 3 - a + c) % 3 == 0 for a in range(-60, 61)]
    return ', '.join(k for k, ok in (('1', all(hits)), ('2', any(hits))) if ok) or 'ไม่มี'
