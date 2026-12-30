"""ข้อ 10 — AC is 4 m 33 cm.

``check`` works with metres and centimetres; c is the 16 cm."""
PARAMS = {'c': 16}
ANSWER = 12
VARIANTS = [{'c': 10}]


def solve(c=16):
    return abs(217 + 200 + c - 445)


def check(c=16):
    m, cm = 2 + 2, 17 + c
    return abs((4 - m) * 100 + 45 - cm)

