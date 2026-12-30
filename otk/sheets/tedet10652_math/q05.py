"""ข้อ 5 — 8, 35, 9, 18 and 72.

``check`` adds in another order; g is the number of girls."""
PARAMS = {'g': 37}
ANSWER = 142
VARIANTS = [{'g': 39}]


def solve(g=37):
    a = 15 - 7
    b = 8 + 10 + a + 9
    c = g - 9 - 12 - 7
    d = 9 + c
    return a + b + c + d + b + g


def check(g=37):
    a = next(x for x in range(99) if x + 7 == 15)
    c = next(x for x in range(99) if 9 + 12 + 7 + x == g)
    boys, all_schools = [8, 10, a, 9], [17, 22, 15, 9 + c]
    return a + sum(boys) + c + all_schools[3] + sum(all_schools)

