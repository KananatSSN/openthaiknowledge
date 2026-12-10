"""ข้อ 1.30 — the baskets cost 75, 66, 70 and 69 baht: option 2 is cheapest.

The answer is the cheapest option. ``check`` totals item by item."""

PARAMS = {'prices': (('hard', 25), ('draw', 12), ('pencil', 8), ('pen', 15), ('eraser', 5), ('ruler', 10), ('compass', 45), ('colour', 38)), 'baskets': ((('hard', 2), ('pen', 1), ('ruler', 1)), (('compass', 1), ('eraser', 1), ('pencil', 2)), (('draw', 2), ('colour', 1), ('pencil', 1)), (('pen', 3), ('draw', 2)))}
ANSWER = 2
VARIANTS = [{'baskets': ((('hard', 2), ('pen', 1), ('ruler', 1)), (('compass', 1), ('eraser', 1), ('pencil', 4)))}, {'baskets': ((('pen', 3), ('draw', 1)), (('draw', 2), ('colour', 1)))}, {'baskets': ((('hard', 1),), (('compass', 1),))}]


def solve(prices=(('hard', 25), ('draw', 12), ('pencil', 8), ('pen', 15), ('eraser', 5), ('ruler', 10), ('compass', 45), ('colour', 38)), baskets=((('hard', 2), ('pen', 1), ('ruler', 1)), (('compass', 1), ('eraser', 1), ('pencil', 2)), (('draw', 2), ('colour', 1), ('pencil', 1)), (('pen', 3), ('draw', 2)))):
    p = dict(prices)
    tot = [sum(p[k] * n for k, n in b) for b in baskets]
    return tot.index(min(tot)) + 1


def check(prices=(('hard', 25), ('draw', 12), ('pencil', 8), ('pen', 15), ('eraser', 5), ('ruler', 10), ('compass', 45), ('colour', 38)), baskets=((('hard', 2), ('pen', 1), ('ruler', 1)), (('compass', 1), ('eraser', 1), ('pencil', 2)), (('draw', 2), ('colour', 1), ('pencil', 1)), (('pen', 3), ('draw', 2)))):
    p = dict(prices)
    tot = []
    for b in baskets:
        t = 0
        for k, n in b:
            for _ in range(n):
                t += p[k]
        tot.append(t)
    return tot.index(min(tot)) + 1
