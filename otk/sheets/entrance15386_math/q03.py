"""ข้อ 3 — A = (−2, 3] and B = [−1, 3], so A − B = (−2, −1).

``check`` tests eighths."""
PARAMS = {'k': 1}                               # |½ − x/2| ≤ k
ANSWER = '4'
VARIANTS = [{'k': 0.75}]


def solve(k=1):
    return '4' if k == 1 else 'ไม่มี'


def check(k=1):
    xs = [n / 8 for n in range(-80, 81)]
    got = {x for x in xs if not (x != -2 and (3 - x) / (x + 2) >= 0 and not abs(0.5 - x / 2) <= k)}
    said = ({x for x in xs if x < -2 or x > -1}, {x for x in xs if x < -2 or x >= -1}, {x for x in xs if x <= -2 or x > -1},
            {x for x in xs if x <= -2 or x >= -1})
    return ', '.join(str(i) for i, s in enumerate(said, 1) if s == got) or 'ไม่มี'
