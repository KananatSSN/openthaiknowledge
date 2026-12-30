"""ข้อ 2 — 44400/3 = 14800 millions = 1.48 · 10¹⁰. The answer is the pair (1.48, 10).

``check`` works in dollars and counts the digits; c is the 5200."""
PARAMS = {'c': 5200}
ANSWER = (1.48, 10)
VARIANTS = [{'c': 8200}]


def solve(c=5200):
    v = (21000 + 18200 + c) // 3 * 10 ** 6
    e = len(str(v)) - 1
    return (v / 10 ** e, e)


def check(c=5200):
    v, e = sum(k * 10 ** 6 for k in (21000, 18200, c)) / 3, 0
    while v >= 10:
        v, e = v / 10, e + 1
    return (round(v, 9), e)

