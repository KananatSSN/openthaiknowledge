"""ข้อ 8 — both sides are positive, so turning them over turns the sign; the others need the sign of y or m.

``check`` looks for numbers that break each option."""
PARAMS = {'y_pos': False}                       # y > 0 is given as well
ANSWER = '1'
VARIANTS = [{'y_pos': True}]


def solve(y_pos=False):
    return '1, 2' if y_pos else '1'


def check(y_pos=False):
    v = [k / 2 for k in range(-6, 7) if k]
    left = {1, 2, 3, 4}
    for x in v:
        for y in v:
            for z in v:
                if x / y > z > 0 and (y > 0 or not y_pos):
                    for m in (-1, 1):
                        said = (y * z / x < 1, x > y * z, m * y / x < m * z, m * x / y > m * z)
                        left &= {i for i, t in enumerate(said, 1) if t}
    return ', '.join(map(str, sorted(left)))
