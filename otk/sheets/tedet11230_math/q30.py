"""ข้อ 30 — From c to d the distance does not change, so Jane stands still. The answer is the option number.

``check`` compares the speeds; o lists the claimed movement in each part."""
PARAMS = {'o': ('stand', 'fast', 'slow', 'slow', 'fast')}
ANSWER = 4
VARIANTS = [{'o': ('stand', 'fast', 'fast', 'stand', 'fast')}]


def solve(o=('stand', 'fast', 'slow', 'slow', 'fast')):
    true = ('stand', 'fast', 'slow', 'stand', 'fast')
    return next(k for k in range(5) if o[k] != true[k]) + 1


def check(o=('stand', 'fast', 'slow', 'slow', 'fast')):
    t, left = (0, 1, 5, 7, 8, 10), (90, 90, 25, 15, 15, 0)       # read from the graph
    speed = [(left[k] - left[k + 1]) / (t[k + 1] - t[k]) for k in range(5)]
    name = ['stand' if v == 0 else 'slow' if v < 6 else 'fast' for v in speed]
    wrong = [k + 1 for k in range(5) if name[k] != o[k]]
    return wrong[0] if len(wrong) == 1 else None
