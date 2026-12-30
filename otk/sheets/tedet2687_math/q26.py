"""ข้อ 26 — Together 90 cm a second, the difference is 10 cm.

``check`` tries the step lengths; t is the 180 seconds."""
PARAMS = {'t': 180}
ANSWER = 40
VARIANTS = [{'t': 60}]


def solve(t=180):
    return (1800 // 20 - 1800 // t) // 2


def check(t=180):
    for a in range(1, 90):
        b = 1800 // 20 - a
        if b > a and b * t - a * t == 1800:
            return a
    return None

