"""ข้อ 21 — The squares stand at 2, 5, 8, 11 and so on. The answer is the option number.

``check`` lays the row; o lists the places."""
PARAMS = {'o': (11, 12, 16, 18, 19)}
ANSWER = 1
VARIANTS = [{'o': (12, 16, 17, 18, 19)}]


def solve(o=(11, 12, 16, 18, 19)):
    return [n % 3 == 2 for n in o].index(True) + 1


def check(o=(11, 12, 16, 18, 19)):
    row = ''
    while len(row) < max(o):
        row += 'csc'
    shapes = [row[n - 1] for n in o]
    odd = [k for k, s in enumerate(shapes, 1) if shapes.count(s) == 1]
    return odd[0] if len(odd) == 1 else None

