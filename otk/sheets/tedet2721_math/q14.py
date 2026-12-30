"""ข้อ 14 — 56%, 50% and 55%. The answer is the option number.

``check`` compares the votes crosswise; o lists the orders."""
PARAMS = {'o': ('123', '132', '213', '231', '321')}
ANSWER = 2
VARIANTS = [{'o': ('132', '123', '213', '231', '321')}]


def solve(o=('123', '132', '213', '231', '321')):
    p = {'1': 14 * 100 // 25, '2': 15 * 100 // 30, '3': 11 * 100 // 20}
    return o.index(''.join(sorted(p, key=p.get, reverse=True))) + 1


def check(o=('123', '132', '213', '231', '321')):
    votes = {'1': (14, 11), '2': (15, 15), '3': (11, 9)}
    more = lambda x, y: votes[x][0] * votes[y][1] > votes[y][0] * votes[x][1]
    return next(k for k, (x, y, z) in enumerate(o, 1) if more(x, y) and more(y, z))

