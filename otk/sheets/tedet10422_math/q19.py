"""ข้อ 19 — The four corners fall off. The answer is the option number.

``check`` unfolds the cut sheet step by step; o lists the options, cut into 4 by 4 boxes where that is possible."""
PARAMS = {'o': ['X..X/XXXX/XXXX/X..X', '.XX./XXXX/XXXX/.XX.', 'octagon', 'star', 'XXXX/X..X/X..X/XXXX']}
ANSWER = 2
VARIANTS = [{'o': ['.XX./XXXX/XXXX/.XX.', 'octagon', 'star', 'XXXX/X..X/X..X/XXXX', 'X..X/XXXX/XXXX/X..X']}]


def solve(o=['X..X/XXXX/XXXX/X..X', '.XX./XXXX/XXXX/.XX.', 'octagon', 'star', 'XXXX/X..X/X..X/XXXX']):
    # middle of a box, measured from the centre of the sheet, folded onto the triangle
    rows = []
    for y in (-3, -1, 1, 3):
        rows.append(''.join('.' if max(abs(x), abs(y)) > 2 and min(abs(x), abs(y)) > 2 else 'X' for x in (-3, -1, 1, 3)))
    return o.index('/'.join(rows)) + 1


def check(o=['X..X/XXXX/XXXX/X..X', '.XX./XXXX/XXXX/.XX.', 'octagon', 'star', 'XXXX/X..X/X..X/XXXX']):
    # points of the triangle left of the cut, from the centre to the right and down
    keep = {(x, y) for x in range(1, 40) for y in range(1, 40) if y > x and x < 20 and x % 2 and y % 2 == 0}
    keep |= {(y, x) for x, y in keep}
    keep |= {(x, -y) for x, y in keep}
    keep |= {(-x, y) for x, y in keep}
    boxes = {((x + 40) // 20, (y + 40) // 20) for x, y in keep}
    text = '/'.join(''.join('.X'[(x, y) in boxes] for x in range(4)) for y in range(4))
    return next(k for k, t in enumerate(o, 1) if t == text)

