"""ข้อ 22 — 828 against 820 baht. The answer is the option number.

``check`` works in per cent of the label; o lists the cheaper shop and the difference."""
PARAMS = {'o': ('A10', 'A8', 'B10', 'B8', 'same')}
ANSWER = 4
VARIANTS = [{'o': ('B8', 'A10', 'A8', 'B10', 'same')}]


def solve(o=('A10', 'A8', 'B10', 'B8', 'same')):
    a = 1000 * 92 // 100 * 90 // 100
    b = 1000 * 90 // 100 - 1000 * 8 // 100
    return o.index('same' if a == b else f'A{b - a}' if a < b else f'B{a - b}') + 1


def check(o=('A10', 'A8', 'B10', 'B8', 'same')):
    paid = {'A': 920 - 92, 'B': 1000 - 100 - 80}
    fit = [k for k, x in enumerate(o, 1) if x != 'same' and paid['AB'[x[0] == 'A']] - paid[x[0]] == int(x[1:])]
    return fit[0] if len(fit) == 1 else None

