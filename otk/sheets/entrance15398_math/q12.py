"""ข้อ 12 — |x| ≠ 1; for |x| < 1 the value is at most −2, for |x| > 1 it is positive.

``check`` solves for |x| at each value."""
PARAMS = {'k': 2}                               # k/(|x| − 1)
ANSWER = '4'
VARIANTS = [{'k': -2}]


def solve(k=2):
    return '4' if k == 2 else 'ไม่มี'


def check(k=2):
    G = [j / 4 for j in range(-40, 41)]
    D = [x for x in G if abs(x) - 1 != 0]
    R = [y for y in G if y != 0 and 1 + k / y >= 0]
    dom = (lambda x: x != 1, lambda x: x not in (1, -1), lambda x: x != 1, lambda x: x not in (1, -1))
    ran = (lambda y: -2 <= y < 0, lambda y: -2 <= y <= 0, lambda y: y <= -2 or y > 0, lambda y: y <= -2 or y > 0)
    return ', '.join(str(i) for i, (d, r) in enumerate(zip(dom, ran), 1) if D == [x for x in G if d(x)] and R == [y for y in G if r(y)]) or 'ไม่มี'
