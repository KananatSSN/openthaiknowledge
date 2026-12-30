"""ข้อ 5 — f rises and is steeper than g: 1/a > b > 1, so 0 < a < 1 and 0 < ab < 1.

``check`` picks many a, b that give such graphs and tests the options; swap = True makes g the steeper one."""
PARAMS = {'swap': False}
ANSWER = '1'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    # g steeper: b > 1/a > 1
    return '2' if swap else '1'


def check(swap=False):
    rules = {'1': lambda a, b: 0 < a < 1 and 0 < a * b < 1, '2': lambda a, b: 0 < a < 1 and a * b > 1,
             '3': lambda a, b: 0 < a < 1 and a / b > 1, '4': lambda a, b: a > 1 and a * b > 1,
             '5': lambda a, b: a > 1 and 0 < a * b < 1}
    good = set(rules)
    grid = [k / 10 + 0.03 for k in range(1, 60)]
    for a in grid:
        for b in grid:
            f, g = [(1 / a) ** x for x in (0.5, 1, 2)], [b ** x for x in (0.5, 1, 2)]
            low, high = (f, g) if swap else (g, f)
            if 1 < low[0] < low[1] < low[2] and all(h > w for h, w in zip(high, low)):
                good = {k for k in good if rules[k](a, b)}
    return ', '.join(sorted(good))
