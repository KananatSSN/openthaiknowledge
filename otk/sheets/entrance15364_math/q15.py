"""ข้อ 15 — f(k) must pass 3: −1 gives 2, 0 gives 1, 2 gives 3 and 3 gives 4, so k = 3; g(4) = 7.

``check`` runs through whole numbers from far below."""
PARAMS = {'over': 5}
ANSWER = 7
VARIANTS = [{'over': 7}, {'over': 3}]


def _f(x):
    return 2 if x <= -1 else (x - 1) ** 2 if x < 2 else x + 1


def solve(over=5):
    if over < 4:                        # f = 2 already passes, for every x up to −1
        k = -10 ** 6
    else:
        k = over - 2                    # k + 1 + 2 > over
    return _f(_f(k)) + 2


def check(over=5):
    k = next(k for k in range(-1000, 1000) if _f(k) + 2 > over)
    return _f(_f(k)) + 2
