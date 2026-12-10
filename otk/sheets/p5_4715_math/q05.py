"""ข้อ 5 — 36 + 68 + 13 + 28 = 145 cm (option 4).

The answer is the sum of the four sides. ``check`` walks round the trapezoid."""

PARAMS = {'sides': [36, 68, 13, 28]}
ANSWER = 145
VARIANTS = [{'sides': [30, 60, 15, 25]}, {'sides': [40, 72, 20, 24]}, {'sides': [22, 50, 17, 21]}]


def solve(sides=[36, 68, 13, 28]):
    return sum(sides)


def check(sides=[36, 68, 13, 28]):
    t = 0
    for i in range(4):
        t += sides[i]
    return t
