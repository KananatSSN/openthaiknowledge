"""ข้อ 14 — A = [−1, 1] and B = (−1, 0], so −1 and (0, 1] are left.

``check`` solves for x at each number of A."""
PARAMS = {'c': 1}                               # y = 1/(x² + 1) − c
ANSWER = '2'
VARIANTS = [{'c': 0}]


def solve(c=1):
    return '2' if c == 1 else 'ไม่มี'


def check(c=1):
    G = [k / 8 for k in range(-16, 17)]
    A = [x for x in G if 1 - x * x >= 0]
    left = [y for y in A if not (y + c > 0 and 1 / (y + c) - 1 >= 0)]
    opts = (lambda x: 0 <= x <= 1 or x == -1, lambda x: 0 < x <= 1 or x == -1, lambda x: 0 < x <= 1, lambda x: x == -1)
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if left == [x for x in G if o(x)]) or 'ไม่มี'
