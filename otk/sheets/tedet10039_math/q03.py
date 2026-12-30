"""ข้อ 3 — a = 85 and b = 100.

``check`` measures both angles from the same side; s is the 100°."""
PARAMS = {'s': 100}
ANSWER = 15
VARIANTS = [{'s': 110}]


def solve(s=100):
    return abs(85 - s)


def check(s=100):
    # angles above the lines on the left: 180 − 100 is the angle beside b
    b = 180 - (180 - s)
    a = 180 - (180 - 85)
    return max(a, b) - min(a, b)

