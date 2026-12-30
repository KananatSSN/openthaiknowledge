"""ข้อ 1 — Two apples weigh three doughnuts. The answer is the option number.

``check`` puts numbers in for the weights; o lists apples, muffins and doughnuts."""
PARAMS = {'o': [(1, 0, 0), (0, 0, 2), (1, 0, 2), (1, 1, 0), (0, 1, 1)]}
ANSWER = 5
VARIANTS = [{'o': [(0, 0, 2), (1, 0, 2), (1, 1, 0), (0, 1, 1), (1, 0, 0)]}]


def solve(o=[(1, 0, 0), (0, 0, 2), (1, 0, 2), (1, 1, 0), (0, 1, 1)]):
    # grapes = 2 apples + 1 muffin + 1 doughnut − 3 doughnuts, and 2 apples = 3 doughnuts
    return [tuple(x) for x in o].index((0, 1, 1 + 3 - 3)) + 1


def check(o=[(1, 0, 0), (0, 0, 2), (1, 0, 2), (1, 1, 0), (0, 1, 1)]):
    good = set(range(1, len(o) + 1))
    for k in range(1, 6):
        for muffin in range(1, 12):
            apple, nut = 3 * k, 2 * k
            grapes = 2 * apple + muffin + nut - 3 * nut
            good = {g for g in good if sum(n * w for n, w in zip(o[g - 1], (apple, muffin, nut))) == grapes}
    assert len(good) == 1
    return good.pop()

