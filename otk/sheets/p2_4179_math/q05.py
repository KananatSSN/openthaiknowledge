"""ข้อ 5 — 600 + 70 + 4 = 674 (option 2).

The answer is the sum of the place values. ``check`` writes the digits side by side."""

PARAMS = {'parts': [600, 70, 4]}
ANSWER = 674
VARIANTS = [{'parts': [600, 40, 7]}, {'parts': [700, 60, 4]}, {'parts': [300, 0, 9]}]


def solve(parts=[600, 70, 4]):
    return sum(parts)


def check(parts=[600, 70, 4]):
    return int(str(parts[0] // 100) + str(parts[1] // 10) + str(parts[2]))
