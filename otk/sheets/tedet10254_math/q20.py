"""ข้อ 20 — 246 + 328 + 76 + 158.

``check`` uses the places on the road; d lists the distances from one place to the next."""
PARAMS = {'d': (140, 30, 76, 82)}
ANSWER = 808
VARIANTS = [{'d': (150, 30, 76, 82)}]


def solve(d=(140, 30, 76, 82)):
    a, b, c, e = d
    return (a + b + c) + (a + b + c + e) + c + (c + e)


def check(d=(140, 30, 76, 82)):
    at = [0]
    for x in d:
        at.append(at[-1] + x)
    home, shop, police, bank, school = at
    return (bank - home) + (school - home) + (bank - police) + (school - police)

