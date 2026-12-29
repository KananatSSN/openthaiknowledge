"""ข้อ 2 — x must be nearer to 4 than to −1: x > 3/2.

``check`` tests quarters."""
PARAMS = {'a': 4, 'b': -1}
ANSWER = 'x > 1.5'
VARIANTS = [{'a': 6}, {'a': -4, 'b': 1}]


def solve(a=4, b=-1):
    return f'x {">" if a > b else "<"} {(a + b) / 2:g}'


def check(a=4, b=-1):
    xs = [k / 4 for k in range(-400, 401)]
    good = [x for x in xs if abs(x - a) < abs(x - b)]
    return f'x > {good[0] - 0.25:g}' if good[-1] == 100 else f'x < {good[-1] + 0.25:g}'
