"""ข้อ 22 — The numbers of girls have the product 84: 6 · 14 (sum 20, not allowed) or 7 · 12, so (7 · 8 + 13 · 12)/400 = 0.53.

``check`` searches all numbers; p is the 0.21 in percent."""
PARAMS = {'p': 21}
ANSWER = 0.53
VARIANTS = [{'p': 33}]


def solve(p=21):
    a, b = next((a, 4 * p // a) for a in range(1, 21) if 4 * p % a == 0 and 4 * p // a <= 20 and a + 4 * p // a != 20)
    return round((20 * (a + b) - 2 * a * b) / 400, 9)


def check(p=21):
    values = set()
    for girls1 in range(21):
        for girls2 in range(21):
            if girls1 + girls2 != 20 and girls1 * girls2 == 4 * p:
                values.add(round(girls1 / 20 * (1 - girls2 / 20) + (1 - girls1 / 20) * girls2 / 20, 9))
    assert len(values) == 1
    return values.pop()
