"""ข้อ 4 — the days off come every 6, 8 and 9 days, together every 72; the 4th joint visit is 216 days after 1 March 2567: 3 October
2567 (option 2).

The answer is the option. ``opts`` are the choices as days after 1 March 2567. ``check`` steps day by day."""

PARAMS = {'work': (5, 7, 8), 'k': 4, 'opts': (144, 216, 288, 560)}
ANSWER = 2
VARIANTS = [{'k': 5, 'opts': (144, 216, 288, 560)}, {'work': (5, 7, 11), 'opts': (144, 216, 288, 432)}, {'k': 2, 'opts': (72, 216, 288, 560)}]
NOTE = 'Dates are given as day counts after 1 March 2567 (31 + 30 + 31 + 30 + 31 + 31 + 30 + 2 = 216 for 3 October).'


def solve(work=(5, 7, 8), k=4, opts=(144, 216, 288, 560)):
    import math
    L = math.lcm(*(w + 1 for w in work))
    d = (k - 1) * L
    return opts.index(d) + 1 if d in opts else None


def check(work=(5, 7, 8), k=4, opts=(144, 216, 288, 560)):
    meets, d = 0, -1
    while meets < k:
        d += 1
        if all(d % (w + 1) == 0 for w in work):
            meets += 1
    return opts.index(d) + 1 if d in opts else None
