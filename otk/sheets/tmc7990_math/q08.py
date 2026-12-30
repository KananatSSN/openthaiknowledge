"""ข้อ 8 — 38 · 2565 = 97470, which contains a 4.

``check`` goes down from 99999; d is the 2565."""
PARAMS = {'d': 2565}
ANSWER = (4,)
VARIANTS = [{'d': 2566}]


def solve(d=2565):
    n = 99999 // d * d
    return tuple(k for k in (5, 4, 3, 2, 1) if str(k) in str(n)) or 'ไม่มี'


def check(d=2565):
    n = 99999
    while n % d:
        n -= 1
    digits = set()
    while n:
        digits.add(n % 10)
        n //= 10
    return tuple(k for k in (5, 4, 3, 2, 1) if k in digits) or 'ไม่มี'
