"""ข้อ 5 — The distances to 3 and 4 add to 1 exactly between them: [3, 4].

``check`` tests eighths."""
PARAMS = {'s': 1}
ANSWER = '2'
VARIANTS = [{'s': 3}]


def solve(s=1):
    return '2' if s == 1 else 'ไม่มี'


def check(s=1):
    G = [k / 8 for k in range(-40, 81)]
    opts = (lambda x: x in (3, 4), lambda x: abs(x - 7 / 2) <= 1 / 2, lambda x: x < 4, lambda x: x >= 3)
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all((abs(x - 4) + abs(x - 3) == s) == o(x) for x in G)) or 'ไม่มี'
