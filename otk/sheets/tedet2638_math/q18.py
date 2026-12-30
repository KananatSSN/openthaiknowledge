"""ข้อ 18 — Every 2 hours, and every 2 hours 15 minutes: 14 · 12.

``check`` tries the hours; s is the start 5:15 in minutes and g the step of the second line."""
PARAMS = {'s': 315, 'g': 135}
ANSWER = 168
VARIANTS = [{'s': 255, 'g': 135}]


def solve(s=315, g=135):
    return (12 + 2) * ((s + 3 * g) // 60)


def check(s=315, g=135):
    first = next(h for h in range(24) if h * 60 + 30 - (12 * 60 + 30) == 16 * 60 + 30 - (h * 60 + 30))
    second = next(h for h in range(24) if h * 60 - (s + 2 * g) == (s + 4 * g) - h * 60)
    return first * second

