"""ข้อ 6 — 125 and 140.

``check`` works with directions; a, b and c are the 30°, the 25° and the 40°."""
PARAMS = {'a': 30, 'b': 25, 'c': 40}
ANSWER = 15
VARIANTS = [{'a': 35, 'b': 25, 'c': 40}]


def solve(a=30, b=25, c=40):
    return abs((180 - a - b) - (180 - c))


def check(a=30, b=25, c=40):
    one = next(x for x in range(1, 180) if a + x + b == 180)
    two = next(x for x in range(1, 180) if x + c == 180)
    return max(one, two) - min(one, two)

