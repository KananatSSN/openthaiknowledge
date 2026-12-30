"""ข้อ 13 — 15,000,000 cm.

``check`` counts the digits; u is the length on the map."""
PARAMS = {'u': 3}
ANSWER = 8
VARIANTS = [{'u': 30}]


def solve(u=3):
    return len(str(u * 50 * 1000 * 100))


def check(u=3):
    n, digits = u * 50 * 100000, 0
    while n:
        n //= 10
        digits += 1
    return digits

