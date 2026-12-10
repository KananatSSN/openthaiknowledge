"""ข้อ 4 — 12 + 20 + 6 + 9 = 47 cm (option 3).

The answer is the sum of the four sides. ``check`` walks round the trapezoid."""

PARAMS = {'sides': [12, 20, 6, 9]}
ANSWER = 47
VARIANTS = [{'sides': [10, 18, 7, 8]}, {'sides': [15, 25, 9, 11]}, {'sides': [8, 14, 5, 6]}]


def solve(sides=[12, 20, 6, 9]):
    return sum(sides)


def check(sides=[12, 20, 6, 9]):
    t = 0
    for i in range(4):
        t += sides[i]
    return t
