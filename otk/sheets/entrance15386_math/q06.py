"""ข้อ 6 — x > −2, x > 3 and x < 4.

``check`` tests eighths."""
PARAMS = {'b': 3}
ANSWER = '1'
VARIANTS = [{'b': 2}]


def solve(b=3):
    return {3: '1', 2: '3'}[b]


def check(b=3):
    xs = [k / 8 for k in range(-80, 81)]
    got = {x for x in xs if min(x + 2, x - b, 4 - x) > 0}
    said = ({x for x in xs if 3 < x < 4}, {x for x in xs if 2 < x < 3}, {x for x in xs if 2 < x < 4},
            {x for x in xs if 0 < x < 2 or 3 < x < 4})
    return ', '.join(str(i) for i, s in enumerate(said, 1) if s == got)
