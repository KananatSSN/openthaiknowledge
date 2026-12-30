"""ข้อ 17 — x = 55 and y = 70.

``check`` follows the light with directions; a is the 55°."""
PARAMS = {'a': 55}
ANSWER = 125
VARIANTS = [{'a': 60}]


def solve(a=55):
    return a + (180 - 2 * a)


def check(a=55):
    # directions in degrees: the light 0, the mirrors −a; a mirror at m turns d into 2m − d
    mirror = -a
    first = 2 * mirror - 0
    second = 2 * mirror - first
    y = abs(180 - abs(first))
    x = abs(second - mirror)
    return x + y

