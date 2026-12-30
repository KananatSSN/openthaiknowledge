"""ข้อ 9 — Before the second round 98, 392, 98 and before the first 343, 196, 49.

``check`` plays the game for all starts; m is the 196."""
PARAMS = {'m': 196}
ANSWER = 343
VARIANTS = [{'m': 80}]


def solve(m=196):
    lisa, kim, thomas = m // 2, m + m // 2 + m // 2, m // 2
    return lisa + kim // 2 + thomas // 2


def check(m=196):
    for thomas in range(1, m):
        for kim in range(1, 3 * m - thomas):
            lisa = 3 * m - thomas - kim
            a, b, c = lisa - kim - thomas, 2 * kim, 2 * thomas
            if (2 * a, b - a - c, 2 * c) == (m, m, m):
                return lisa
    return None

