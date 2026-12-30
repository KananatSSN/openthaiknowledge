"""ข้อ 20 — 2563 = 9 · 284 + 7, so N = 7999…9 and N + 1 = 8000…0.

``check`` builds N digit by digit from the right; s is the 2563."""
PARAMS = {'s': 2563}
ANSWER = 8
VARIANTS = [{'s': 2561}]


def solve(s=2563):
    return s % 9 + 1 if s % 9 else 1


def check(s=2563):
    n, place = 0, 1
    while s:
        d = min(9, s)
        n += d * place
        place *= 10
        s -= d
    n += 1
    while n >= 10:
        n //= 10
    return n
