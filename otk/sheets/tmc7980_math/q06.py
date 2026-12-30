"""ข้อ 6 — ∠COD = ∠GOI = 62°, and on the line DI: 33 + x + 35 + 62 = 180 gives x = 50.

``check`` places the rays one after another and tests that opposite rays are 180° apart; h is ∠GOH."""
PARAMS = {'h': 31}
ANSWER = 50
VARIANTS = [{'h': 28}]


def solve(h=31):
    return 180 - 33 - 35 - 2 * h


def check(h=31):
    found = []
    for x in range(1, 180):
        a, b, c = 0, x, x + 35
        g = c + 180
        i = g + 2 * h
        # I must also be 33° before A, and D is opposite to I between C and E
        if (i + 33) % 360 == a and c < i - 180 < 180 < b + 180 < g:
            found.append(x)
    assert len(found) == 1
    return found[0]
