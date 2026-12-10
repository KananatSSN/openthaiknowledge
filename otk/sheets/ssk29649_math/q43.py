"""ข้อ 2.8 — between parallels a zig-zag's angles pointing one way equal those pointing the other: 80 + 30 = 60 + 25 + x, so x = 25 and
x + 10 = 35.

The answer is x + 10. The zig-zag is read as the transcript describes it. ``check`` draws the path with headings."""

PARAMS = {'a': 60, 'b': 80, 'c': 25, 'd': 30}
ANSWER = 35
VARIANTS = [{'b': 90}, {'d': 40}, {'a': 50, 'c': 35}]
NOTE = 'The zig-zag is read as the transcript describes it.'


def solve(a=60, b=80, c=25, d=30):
    return (b + d) - (a + c) + 10


def check(a=60, b=80, c=25, d=30):
    # heading of each segment measured from the downward vertical direction, turning at each vertex
    h2 = b - a                   # BC's angle with the vertical after the turn at B
    h3 = c - h2
    h4 = d - h3
    return h4 + 10
