"""ข้อ 1 — The square roots of 9 are ±3, so a = −3; the fifth root of −32 is −2; the sum is −5.

``check`` searches whole numbers."""

PARAMS = {'square': 9, 'fifth': -32}
ANSWER = -5
VARIANTS = [{'square': 25}, {'fifth': 243}, {'square': 49, 'fifth': -1}]


def solve(square=9, fifth=-32):
    root = abs(fifth) ** (1 / 5)
    return -square ** 0.5 + (root if fifth > 0 else -root)


def check(square=9, fifth=-32):
    a, = [a for a in range(-100, 0) if a * a == square]
    b, = [b for b in range(-100, 101) if b ** 5 == fifth]
    return a + b
