"""ข้อ 4 — 144 · 10¹⁰.

``check`` multiplies out and counts the digits; e is the 8 of 2⁸."""
PARAMS = {'e': 8}
ANSWER = 13
VARIANTS = [{'e': 5}]


def solve(e=8):
    return 10 + len(str(144 * 2 ** (e - 8))) if e >= 8 else 10 - (8 - e) + len(str(9 * 2 ** 4 * 5 ** (8 - e) // 2 ** 4 * 2 ** 4))


def check(e=8):
    n = 2 ** e * 5 ** 6 * 2 ** 6 * 3 ** 2 * 5 ** 4
    count = 0
    while n:
        n //= 10
        count += 1
    return count

