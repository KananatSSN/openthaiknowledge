"""ข้อ 8 — 2(17 + 25) = 84 against 4·15 = 60: 24 cm less (option 4).

The answer is the difference. ``check`` walks both boundaries."""

PARAMS = {'s': 15, 'w': 17, 'ln': 25}
ANSWER = 24
VARIANTS = [{'s': 20}, {'w': 10}, {'s': 9, 'w': 6, 'ln': 14}]


def solve(s=15, w=17, ln=25):
    return 2 * (w + ln) - 4 * s


def check(s=15, w=17, ln=25):
    return sum((w, ln, w, ln)) - sum((s,) * 4)
