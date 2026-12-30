"""ข้อ 1 — 5 covers 3, 3 covers 4, 4 covers 2, 2 covers 1. The answer is the option number.

``check`` lays the sheets for every option and compares the pictures; o lists the options."""
PARAMS = {'o': ('12345', '45321', '53421', '54312', '35214')}
ANSWER = 3
VARIANTS = [{'o': ('53421', '45321', '12345', '54312', '35214')}]


def solve(o=('12345', '45321', '53421', '54312', '35214')):
    covers = ('53', '34', '32', '41', '42', '21')
    fit = [k for k, x in enumerate(o, 1) if all(x.index(a) < x.index(b) for a, b in covers)]
    return fit[0] if len(fit) == 1 else None


def check(o=('12345', '45321', '53421', '54312', '35214')):
    corner = {'1': (0, 0), '2': (1, 0), '3': (2, 0), '4': (1, 1), '5': (3, 1)}
    seen = ['1233 ', '14355', ' 4455']
    fit = []
    for k, x in enumerate(o, 1):
        table = [[' '] * 5 for _ in range(3)]
        for sheet in reversed(x):
            a, b = corner[sheet]
            for i in range(2):
                for j in range(2):
                    table[b + i][a + j] = sheet
        if [''.join(r) for r in table] == seen:
            fit.append(k)
    return fit[0] if len(fit) == 1 else None

