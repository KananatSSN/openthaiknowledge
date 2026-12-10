"""ข้อ 1 — angles 65° and 25° leave 90° at U, so UTV is a right triangle (option 3).

The answer is "acute", "right" or "obtuse" for the two given angles. ``check`` builds the triangle and uses side lengths."""

PARAMS = {'a': 65, 'b': 25, 'side': 7.5}
ANSWER = "right"
VARIANTS = [{'a': 40}, {'a': 100, 'b': 30}, {'a': 30, 'b': 60}]
NOTE = 'The side 7.5 cm only fixes the size.'


def solve(a=65, b=25, side=7.5):
    c = 180 - a - b
    return "right" if c == 90 or a == 90 or b == 90 else ("obtuse" if max(a, b, c) > 90 else "acute")


def check(a=65, b=25, side=7.5):
    import math
    # T at the origin, V at (side, 0), U where the rays from T and V at angles a and b meet
    ta, tb = math.tan(math.radians(a)), math.tan(math.radians(b))
    x = side * tb / (ta + tb)
    U = (x, x * ta)
    T, V = (0.0, 0.0), (side, 0.0)
    s = sorted([math.dist(T, V) ** 2, math.dist(T, U) ** 2, math.dist(U, V) ** 2])
    if abs(s[2] - s[0] - s[1]) < 1e-9 * s[2]:
        return "right"
    return "obtuse" if s[2] > s[0] + s[1] else "acute"
