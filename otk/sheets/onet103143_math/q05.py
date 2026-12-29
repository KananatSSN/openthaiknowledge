"""ข้อ 5 — |5 − x| = 1/2 gives x = 4.5 and 5.5, which only (−3, 6) contains.

The answer lists the options that contain both solutions. ``check`` finds the solutions on a grid of tenths."""
PARAMS = {'centre': 5, 'times': 2, 'value': 1}
ANSWER = '4'
VARIANTS = [{'centre': -5}, {'centre': 2}]
SPANS = ((-10, -5), (-6, -4), (-4, 5), (-3, 6))


def solve(centre=5, times=2, value=1):
    r = value / times
    return ', '.join(str(i) for i, (a, b) in enumerate(SPANS, 1) if a < centre - r and centre + r < b) or 'ไม่มี'


def check(centre=5, times=2, value=1):
    roots = [k for k in range(-200, 201) if times * abs(10 * centre - k) == 10 * value]      # k/10 is the solution
    return ', '.join(str(i) for i, (a, b) in enumerate(SPANS, 1) if all(10 * a < k < 10 * b for k in roots)) or 'ไม่มี'
