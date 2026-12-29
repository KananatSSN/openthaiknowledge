"""ข้อ 29 — the mode is 75, and skewed to the left puts the mean below it.

``check`` builds marks with 80% at 75 and a tail on the left, and keeps the option that fits."""
PARAMS = {'gap': 6, 'side': 'left'}
ANSWER = 69
VARIANTS = [{'side': 'right'}, {'gap': 9}]


def solve(gap=6, side='left'):
    return 75 - gap if side == 'left' else 75 + gap


def check(gap=6, side='left'):
    for tail in range(0, 101):
        marks = [75] * 80 + [tail] * 10 + [2 * tail - 75] * 10          # the tail goes out one way
        m = sum(marks) / 100
        third = sum((x - m) ** 3 for x in marks)
        if abs(m - 75) == gap and (third < 0) == (side == 'left'):
            return m
    raise ValueError('no such marks')
