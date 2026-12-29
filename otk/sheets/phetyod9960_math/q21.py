"""ข้อ 21 — 7/2 ≡ 26 (mod 45) and 26² ≡ 1, so n ≡ −26 ≡ 19.

``check`` tries n = 1, 2, …"""
PARAMS = {'e': 2547}
ANSWER = 19
VARIANTS = [{'e': 2546}]


def solve(e=2547):
    q = 7 * 23 % 45
    return -(q if e % 2 else q * q) % 45


def check(e=2547):
    n = 1
    while (n * pow(2, e, 45) + pow(7, e, 45)) % 45:
        n += 1
    return n
