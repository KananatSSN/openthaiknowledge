"""ข้อ 17 — 3 kg 610 g.

``check`` works in kilograms and grams; a is the weight of A in grams."""
PARAMS = {'a': 3330}
ANSWER = 613
VARIANTS = [{'a': 3530}]


def solve(a=3330):
    c = a + 1120 - 840
    return c // 1000 + c % 1000


def check(a=3330):
    kg, g = a // 1000 + 1, a % 1000 + 120
    if g < 840:
        kg, g = kg - 1, g + 1000
    g -= 840
    if g >= 1000:
        kg, g = kg + 1, g - 1000
    return kg + g

