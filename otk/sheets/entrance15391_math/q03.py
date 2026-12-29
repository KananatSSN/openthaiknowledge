"""ข้อ 3 — y = 2·(5 − x²)/2 − 3 = 2 − x².

``check`` tries points of g ∘ f in the four equations."""
PARAMS = {'a': 2, 'c': 3}                       # g: ax − y = c
ANSWER = '1'
VARIANTS = [{'a': 0.5, 'c': -1.5}]


def solve(a=2, c=3):
    top, bend = 5 * a / 2 - c, a / 2            # y = top − bend·x²
    return ', '.join(str(i) for i, o in enumerate(((2, 1), (11 / 4, 1 / 4)), 1) if o == (top, bend)) or 'ไม่มี'


def check(a=2, c=3):
    pts = []
    for x in (-3, -1, 0, 0.5, 2, 4):
        u = (5 - x * x) / 2
        pts.append((x, a * u - c))
    opts = (lambda x, y: x * x + y - 2, lambda x, y: x * x + 4 * y - 11,
         lambda x, y: x * x + 4 * x - 2 * y - 5, lambda x, y: 4 * x * x - 12 * x + 2 * y + 4)
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(abs(o(*p)) < 1e-9 for p in pts)) or 'ไม่มี'
