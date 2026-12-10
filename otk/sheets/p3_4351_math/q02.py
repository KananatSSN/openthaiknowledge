"""ข้อ 2 — 4 ขีด + 500 g + 2 ขีด = 400 + 500 + 200 = 1,100 g (option 3).

Each amount is (number, grams per unit): 100 for a ขีด, 1 for a gram. The answer is the total in grams. ``check`` adds gram by gram for each unit."""

PARAMS = {'parts': [(4, 100), (500, 1), (2, 100)]}
ANSWER = 1100
VARIANTS = [{'parts': [(4, 100), (350, 1), (2, 100)]}, {'parts': [(7, 100), (500, 1), (9, 100)]}, {'parts': [(1, 1000), (25, 1), (3, 100)]}]


def solve(parts=[(4, 100), (500, 1), (2, 100)]):
    return sum(a * g for a, g in parts)


def check(parts=[(4, 100), (500, 1), (2, 100)]):
    t = 0
    for a, g in parts:
        for _ in range(a):
            t += g
    return t
