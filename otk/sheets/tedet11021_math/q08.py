"""ข้อ 8 — A and C are wrong. The answer is the option number.

``check`` tests the sentences on rectangles with whole sides; o lists the options."""
PARAMS = {'o': ['ABC', 'BCD', 'BCE', 'ABD', 'BDE']}
ANSWER = 5
VARIANTS = [{'o': ['BCD', 'BCE', 'ABD', 'BDE', 'ABC']}]


def solve(o=['ABC', 'BCD', 'BCE', 'ABD', 'BDE']):
    true = {'A': False, 'B': True, 'C': False, 'D': True, 'E': True}
    good = [k for k, t in enumerate(o, 1) if all(true[x] for x in t)]
    assert len(good) == 1
    return good[0]


def check(o=['ABC', 'BCD', 'BCE', 'ABD', 'BDE']):
    wrong = set()
    for w in range(1, 5):
        for h in range(1, 5):
            p = [(0, 0), (w, 0), (w, h), (0, h)]
            side = [(p[(k + 1) % 4][0] - p[k][0], p[(k + 1) % 4][1] - p[k][1]) for k in range(4)]
            right = [side[k][0] * side[k - 1][0] + side[k][1] * side[k - 1][1] == 0 for k in range(4)]
            pairs = sum(side[k][0] * side[k + 2][1] == side[k][1] * side[k + 2][0] for k in (0, 1))
            equal = len({x * x + y * y for x, y in side}) == 1
            if pairs != 1:
                wrong.add('A')
            if not all(right):
                wrong.add('B')
            if not equal:
                wrong.add('C')
            if w == h and not all(right):
                wrong.add('D')
            if w == h and not equal:
                wrong.add('E')
    return next(k for k, t in enumerate(o, 1) if not wrong & set(t))

