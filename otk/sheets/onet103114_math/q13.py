"""ข้อ 13 — Both domains are all reals; the ranges (−∞, 4] and [0, ∞) meet in [0, 4]. Option 2 holds, the others fail.

``top`` is the 4 of f and ``shift`` the 2 of g. The answer lists the true options. ``check`` samples both functions."""

PARAMS = {'top': 4, 'shift': 2}
ANSWER = '2'
VARIANTS = [{'top': 5}, {'top': 0, 'shift': 0}]


def solve(top=4, shift=2):
    # 4 − x² = |x + 2|: roots on each branch
    def roots(a, b, c):
        d = b * b - 4 * a * c
        return {(-b + s * d ** 0.5) / (2 * a) for s in (1, -1)} if d >= 0 else set()
    meet = {round(x, 9) for x in roots(1, 1, shift - top) if x >= -shift}
    meet |= {round(x, 9) for x in roots(1, -1, -shift - top) if x <= -shift}
    true = {2: top == 4, 4: top == 0, 5: len(meet) == 1}
    return ', '.join(str(k) for k, t in true.items() if t) or 'ไม่มี'


def check(top=4, shift=2):
    xs = [k / 1000 for k in range(-10000, 10001)]
    f, g = [top - x * x for x in xs], [abs(x + shift) for x in xs]
    out = []
    if min(f) >= min(g):
        out.append(1)
    if (min(g), max(f)) == (0, 4):
        out.append(2)
    if min(g) > 0:
        out.append(3)
    if max(f) == 0:
        out.append(4)
    gap = [a - b for a, b in zip(f, g)]
    touch = sum(abs(v) < 1e-9 for v in gap)
    cross = sum(a * b < 0 and min(abs(a), abs(b)) > 1e-9 for a, b in zip(gap, gap[1:]))
    if touch + cross == 1:
        out.append(5)
    return ', '.join(map(str, out)) or 'ไม่มี'
