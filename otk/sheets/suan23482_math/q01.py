"""ข้อ 1 — Boss repeats every ค.ร.น.(4, 6) = 12 h and Paul every ค.ร.น.(7, 3) = 21 h; together every 84 h: Thursday 19.00 (option 3).

The answer is the option. ``opts`` are the choices as hours after Monday 07.00. ``check`` steps hour by hour."""

PARAMS = {'boss': (4, 6), 'paul': (7, 3), 'opts': (28, 72, 84, 100)}
ANSWER = 3
VARIANTS = [{'paul': (7, 4)}, {'boss': (4, 8), 'opts': (28, 72, 168, 100)}, {'paul': (6, 3), 'opts': (12, 72, 84, 100)}]


def solve(boss=(4, 6), paul=(7, 3), opts=(28, 72, 84, 100)):
    import math
    h = math.lcm(*boss, *paul)
    return opts.index(h) + 1 if h in opts else 0


def check(boss=(4, 6), paul=(7, 3), opts=(28, 72, 84, 100)):
    h = 1
    while any(h % x for x in boss + paul):
        h += 1
    return opts.index(h) + 1 if h in opts else 0
