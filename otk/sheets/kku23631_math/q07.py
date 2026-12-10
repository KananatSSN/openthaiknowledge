"""ข้อ 7 — z + w = 4 + 2i and z − w = 2 − 4i give z = 3 − i and w = 1 + 3i, whose product is 6 + 8i.

The answer is the product. ``solve`` solves for z and w; ``check`` uses zw = ((z + w)² − (z − w)²)/4."""

PARAMS = {'s': (4, 2), 'd': (2, -4)}
ANSWER = complex(6, 8)
VARIANTS = [{'s': (2, 0)}, {'d': (0, 2)}, {'s': (6, -2), 'd': (2, 2)}]


def solve(s=(4, 2), d=(2, -4)):
    S, D = complex(*s), complex(*d)
    return ((S + D) / 2) * ((S - D) / 2)


def check(s=(4, 2), d=(2, -4)):
    S, D = complex(*s), complex(*d)
    return (S * S - D * D) / 4
