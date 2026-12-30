"""ข้อ 7 — Clockwise circle, square, triangle. The answer is the option number.

``check`` turns the top; o lists the figures at the back, on the right and on the left."""
PARAMS = {'o': ('TSC', 'SCS', 'STC', 'CTS', 'SCT')}
ANSWER = 3
VARIANTS = [{'o': ('STC', 'SCS', 'TSC', 'CTS', 'SCT')}]


def solve(o=('TSC', 'SCS', 'STC', 'CTS', 'SCT')):
    fit = [k for k, x in enumerate(o, 1) if x in 'CSTCS']
    return fit[0] if len(fit) == 1 else None


def check(o=('TSC', 'SCS', 'STC', 'CTS', 'SCT')):
    top, fit = 'CST', set()
    for _ in range(3):
        top = top[2] + top[:2]
        if top in o:
            fit.add(o.index(top) + 1)
    return fit.pop() if len(fit) == 1 else None

