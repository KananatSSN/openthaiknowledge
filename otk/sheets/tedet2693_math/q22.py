"""ข้อ 22 — Ratchasima is at 70 + 182 = 252 and Pak Chong at 333 − 145 = 188.

``check`` fills the table step by step; d is the way from Pak Chong to Bua Yai."""
PARAMS = {'d': 145}
ANSWER = 64
VARIANTS = [{'d': 140}]


def solve(d=145):
    return 15 + 55 + 182 - (333 - d)


def check(d=145):
    known = {(0, 1): 15, (1, 2): 55, (0, 3): 108, (2, 5): 182, (0, 6): 333, (4, 6): d}
    for _ in range(7):
        for a, b in list(known):
            for c in range(7):
                for x, y, z in ((a, b, c), (a, c, b), (c, a, b)):
                    if x < y < z:
                        if (x, y) in known and (y, z) in known:
                            known[x, z] = known[x, y] + known[y, z]
                        elif (x, y) in known and (x, z) in known:
                            known[y, z] = known[x, z] - known[x, y]
                        elif (y, z) in known and (x, z) in known:
                            known[x, y] = known[x, z] - known[y, z]
    return known.get((4, 5))

