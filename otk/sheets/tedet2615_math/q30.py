"""ข้อ 30 — A dark square is worth 1, 3 or 9 by its column: 18 + 3 + 2. The answer is the option number.

``check`` finds the values that fit the examples; o lists the dark squares, upper row first."""
PARAMS = {'o': ('111111', '101111', '110111', '110110', '100111')}
ANSWER = 2
VARIANTS = [{'o': ('111111', '110111', '101111', '110110', '100111')}]


def solve(o=('111111', '101111', '110111', '110110', '100111')):
    worth = (9, 3, 1, 9, 3, 1)
    return [sum(w for w, ch in zip(worth, p) if ch == '1') for p in o].index(23) + 1


def check(o=('111111', '101111', '110111', '110110', '100111')):
    known = {'000001': 1, '001001': 2, '000010': 3, '000011': 4, '010010': 6, '001101': 11, '100100': 18}
    value = lambda w, p: sum(a for a, ch in zip(w, p) if ch == '1')
    worths = [(a, 3, 1, d, 3, 1) for a in range(19) for d in range(19)]
    worths = [w for w in worths if all(value(w, p) == v for p, v in known.items())]
    assert len(worths) == 1
    return next(k for k, p in enumerate(o, 1) if value(worths[0], p) == 23)
