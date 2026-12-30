"""ข้อ 4 — The left neighbour sits on 9D, three rows further back is 12D. The answer is the option number.

``check`` walks through a plan of the seats; o lists the options."""
PARAMS = {'o': ('11D', '11F', '12D', '12E', '12F')}
ANSWER = 3
VARIANTS = [{'o': ('11D', '12D', '11F', '12E', '12F')}]


def solve(o=('11D', '11F', '12D', '12E', '12F')):
    row, seat = 9, 'E'
    return o.index(f'{row + 3}{chr(ord(seat) - 1)}') + 1


def check(o=('11D', '11F', '12D', '12E', '12F')):
    # the nose points to the left of the picture, so the left hand points down the picture
    plan = {(r, y): f'{r}{s}' for r in range(1, 30) for y, s in enumerate('FED CBA')}
    r, y = next(p for p, s in plan.items() if s == '9E')
    return o.index(plan[r + 3, y + 1]) + 1

