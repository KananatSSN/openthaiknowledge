"""ข้อ 2 — the divisor passes down the chain: gcd(a, b) = gcd(b, 231) = gcd(231, 126).

``check`` works with real a and b."""
from math import gcd

PARAMS = {'r1': 231, 'r2': 126}
ANSWER = 21
VARIANTS = [{'r2': 165}, {'r1': 260, 'r2': 117}]


def solve(r1=231, r2=126):
    while r2:
        r1, r2 = r2, r1 % r2
    return r1


def check(r1=231, r2=126):
    values = {gcd((r1 * q + r2) * p + r1, r1 * q + r2) for p in range(1, 6) for q in range(1, 6)}
    out, = values
    return out
