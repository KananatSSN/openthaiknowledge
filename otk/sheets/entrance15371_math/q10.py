"""ข้อ 10 — 1 − x² ≥ 0 gives [−1, 1], and the root runs from 0 to 1.

``check`` samples the relation."""
PARAMS = {'sign': 1}                            # y = sign · √…
ANSWER = '2'
VARIANTS = [{'sign': -1}]


def solve(sign=1):
    return '2' if sign > 0 else 'ไม่มี'


def check(sign=1):
    xs = [k / 1000 for k in range(-3000, 3001) if 1 - (k / 1000) ** 2 >= 0]
    ys = [sign * ((1 - x * x) / (1 + x * x)) ** 0.5 for x in xs]
    got = (min(xs), max(xs)), (min(ys) + 0, max(ys) + 0)
    full, half = (-1, 1), (0, 1)
    return ', '.join(str(i) for i, o in enumerate(((full, full), (full, half), (half, full), (half, half)), 1) if o == got) or 'ไม่มี'
