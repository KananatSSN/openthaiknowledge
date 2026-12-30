"""ข้อ 16 — 25 + 20 = 45 against 40, 35 and 40. The answer is the option number.

``check`` takes the young viewers away from the totals; y is the number between 15 and 30 in the first period."""
PARAMS = {'y': 25}
ANSWER = 1
VARIANTS = [{'y': 10}]


def solve(y=25):
    v = [y + 20, 40, 35, 40]
    m = [k for k, x in enumerate(v, 1) if x == max(v)]
    return m[0] if len(m) == 1 else tuple(m)


def check(y=25):
    rows = ((20, y, 20), (10, 30, 10), (35, 15, 20), (15, 15, 25))
    old = {k: sum(r) - r[0] for k, r in enumerate(rows, 1)}
    m = tuple(k for k in old if all(old[k] >= x for x in old.values()))
    return m[0] if len(m) == 1 else m

