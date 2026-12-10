"""ข้อ 11 — 39,393 + 38,393 + 39,383 = 117,169 bees (option 1).

The answer is the total. ``check`` adds column by column with carries."""

PARAMS = {'xs': [39393, 38393, 39383]}
ANSWER = 117169
VARIANTS = [{'xs': [39393, 38393, 29383]}, {'xs': [12345, 67890, 11111]}, {'xs': [99999, 1, 50505]}]


def solve(xs=[39393, 38393, 39383]):
    return sum(xs)


def check(xs=[39393, 38393, 39383]):
    digits, carry, place = 0, 0, 1
    width = max(len(str(x)) for x in xs)
    for k in range(width + 2):
        col = sum(x // 10 ** k % 10 for x in xs) + carry
        digits += col % 10 * place
        carry, place = col // 10, place * 10
    return digits
