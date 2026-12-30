"""ข้อ 18 — Seven children like cats, so only the third statement is wrong.

``check`` tests the statements; t is the 22 children."""
PARAMS = {'t': 22}
ANSWER = 3
VARIANTS = [{'t': 18}]


def solve(t=22):
    n = {'elephant': 4, 'cat': t - 4 - 6 - 5, 'rabbit': 6, 'tiger': 5}
    return (t == 22) + (len(n) == 4) + (max(n, key=n.get) == 'rabbit') + (min(n, key=n.get) == 'elephant')


def check(t=22):
    cat = next(v for v in range(50) if 4 + v + 6 + 5 == t)
    n = [4, cat, 6, 5]
    wrong = [t != 22, len(n) != 4, any(v >= 6 for v in (4, cat, 5)), any(v <= 4 for v in (cat, 6, 5))]
    return wrong.count(False)

