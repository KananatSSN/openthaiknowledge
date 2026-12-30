"""ข้อ 6 — Square, equilateral triangle and regular hexagon; the rhombus has unequal angles.

``check`` tests sides and angles from the corners; s lists the figures."""
PARAMS = {'s': ('scalene triangle', 'square', 'equilateral triangle', 'regular hexagon', 'curved figure', 'rhombus')}
ANSWER = 3
VARIANTS = [{'s': ('scalene triangle', 'square', 'equilateral triangle', 'rhombus', 'curved figure', 'rhombus')}]


W = complex(0.5, 0.75 ** 0.5)
CORNERS = {'scalene triangle': (0, 6, 4.5 + 2j), 'square': (0, 1, 1 + 1j, 1j), 'equilateral triangle': (0, 1, W),
           'regular hexagon': (1, W, W * W, W ** 3, W ** 4, W ** 5), 'rhombus': (-3, -1j, 3, 1j)}


def solve(s=('scalene triangle', 'square', 'equilateral triangle', 'regular hexagon', 'curved figure', 'rhombus')):
    return sum(x in ('square', 'equilateral triangle', 'regular hexagon') for x in s)


def check(s=('scalene triangle', 'square', 'equilateral triangle', 'regular hexagon', 'curved figure', 'rhombus')):
    count = 0
    for x in s:
        if x not in CORNERS:
            continue                               # a curved side: not a polygon
        p = CORNERS[x]
        step = [p[(i + 1) % len(p)] - p[i] for i in range(len(p))]
        turn = [step[(i + 1) % len(p)] / step[i] for i in range(len(p))]
        if all(abs(abs(v) - abs(step[0])) < 1e-9 for v in step) and all(abs(t - turn[0]) < 1e-9 for t in turn):
            count += 1
    return count

