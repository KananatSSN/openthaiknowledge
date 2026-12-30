"""ข้อ 9 — 9,660 ml.

``check`` drinks cup by cup; c is the size of a cup."""
PARAMS = {'c': 230}
ANSWER = 669
VARIANTS = [{'c': 240}]


def solve(c=230):
    return sum(divmod(3 * 14 * c, 1000))


def check(c=230):
    litres = rest = 0
    for _ in range(14 * 3):
        rest += c
        if rest >= 1000:
            litres, rest = litres + 1, rest - 1000
    return litres + rest

