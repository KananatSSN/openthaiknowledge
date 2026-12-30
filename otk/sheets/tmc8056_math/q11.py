"""ข้อ 11 — (x − 12)(x + 10) = 0, so the radius is 12 and the area 144π. The answer is the number before π.

``check`` searches the positive root; c is the 120."""
PARAMS = {'c': 120}
ANSWER = 144
VARIANTS = [{'c': 80}]


def solve(c=120):
    return (1 + round((1 + c) ** 0.5)) ** 2


def check(c=120):
    r, = [x for x in range(1, 200) if x * x - 2 * x - c == 0]
    return r * r
