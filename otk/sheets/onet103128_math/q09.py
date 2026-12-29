"""ข้อ 9 — The shading covers the whole left side and, on the right, the points above y = x or below y = −x: |y| ≥ x.

``shaded`` gives sample points read off the picture. The answer lists the options that hold for exactly these points.
``check`` tests each option region by region."""
SHADED = ((-3, 0), (-1, 2), (-2, -3), (1, 2), (1, -2))
CLEAR = ((3, 0), (2, 1), (2, -1))
PARAMS = {'shaded': SHADED, 'clear': CLEAR}
ANSWER = '1'
VARIANTS = [{'shaded': CLEAR, 'clear': SHADED}, {'shaded': ((1, 2), (-1, 2)), 'clear': ((-3, 0), (3, 0), (1, -2))}]


def solve(shaded=SHADED, clear=CLEAR):
    options = (lambda x, y: abs(y) >= x, lambda x, y: abs(y) <= x, lambda x, y: y >= abs(x), lambda x, y: y <= abs(x))
    return ', '.join(str(i) for i, f in enumerate(options, 1)
                     if all(f(*p) for p in shaded) and not any(f(*p) for p in clear)) or 'ไม่มี'


def check(shaded=SHADED, clear=CLEAR):
    # the lines y = x and y = −x cut the plane into four parts
    def part(x, y):
        return ('right' if x > 0 else 'left') if abs(x) > abs(y) else ('up' if y > 0 else 'down')
    holds = ({'left', 'up', 'down'}, {'right'}, {'up'}, {'left', 'right', 'down'})
    return ', '.join(str(i) for i, h in enumerate(holds, 1)
                     if all(part(*p) in h for p in shaded) and not any(part(*p) in h for p in clear)) or 'ไม่มี'
