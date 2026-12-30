"""ข้อ 16 — The towers repeat after 4, so the 20th is like the 4th. The answer is the option number.

``check`` moves the top shape to the bottom each time; n is the 20 (c circle, s square, t trapezoid, r rectangle)."""
PARAMS = {'n': 20, 'o': ('cstr', 'strc', 'trcs', 'rcst', 'scrt')}
ANSWER = 4
VARIANTS = [{'n': 18, 'o': ('cstr', 'strc', 'trcs', 'rcst', 'scrt')}]


def solve(n=20, o=('cstr', 'strc', 'trcs', 'rcst', 'scrt')):
    k = (n - 1) % 4
    return o.index('cstr'[k:] + 'cstr'[:k]) + 1


def check(n=20, o=('cstr', 'strc', 'trcs', 'rcst', 'scrt')):
    tower = list('cstr')
    for _ in range(n - 1):
        tower.append(tower.pop(0))
    return [list(w) == tower for w in o].index(True) + 1

