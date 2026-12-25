"""ข้อ 23 — the least value is 22n − 24(n − 1) = 24 − 2n and the greatest 22n − 15(n − 1) = 7n + 15. 16(n − 2) = 17n − 39 gives
n = 7: from 10 to 64, range 54. Both are wrong.

``means`` are those of all, without the least, without the greatest and without both; ``claims`` are 96 and 9. ``check`` tries
n = 3, 4, …"""
from fractions import Fraction

PARAMS = {'means': (22, 24, 15, 16), 'claims': (96, 9)}
ANSWER = 'ไม่มี'
VARIANTS = [{'claims': (54, 7)}, {'claims': (54, 9)}, {'means': (22, 24, 16, 17), 'claims': (30, 6)}]


def solve(means, claims):
    m, high, low, mid = means
    n = Fraction(2 * mid - high - low, mid - high + m - low)
    spread = low + (m - low) * n - high + (high - m) * n
    return ('ก' if spread == claims[0] else '') + ('ข' if n == claims[1] else '') or 'ไม่มี'


def check(means, claims):
    m, high, low, mid = means
    fits = []
    for n in range(3, 200):
        least, most = m * n - high * (n - 1), m * n - low * (n - 1)
        if m * n - least - most == mid * (n - 2):
            fits.append((most - least, n))
    if len(fits) != 1:
        return None
    return ''.join(k for k, v, c in zip('กข', fits[0], claims) if v == c) or 'ไม่มี'
