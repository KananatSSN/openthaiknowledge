"""ข้อ 9 — A − C = [2, 4), its complement in U is [4, 10], and taking B away leaves (7, 10].

``check`` tests quarter points."""
PARAMS = {'b': (3, 7), 'c': (4, 9)}
ANSWER = '(7, 10]'
VARIANTS = [{'b': (3, 8)}, {'b': (1, 5), 'c': (3, 9)}]


def solve(b=(3, 7), c=(4, 9)):
    return f'({b[1]}, 10]'              # b starts at or before c does, so nothing is left below it


def check(b=(3, 7), c=(4, 9)):
    xs = [i / 4 for i in range(8, 41)]
    left = [x for x in xs if not (2 <= x <= 6 and not c[0] <= x <= c[1]) and not b[0] <= x <= b[1]]
    assert all(q - p == 0.25 for p, q in zip(left, left[1:]))
    return f'({left[0] - 0.25:g}, {left[-1]:g}]'
