"""ข้อ 16 — Xylophone 160, long drum 120 and cymbals 25.

``check`` compares the numbers of pupils; n is the number in the lower class."""
PARAMS = {'n': 500}
ANSWER = 305
VARIANTS = [{'n': 600}]


def solve(n=500):
    two = [32, 23, 100 - 32 - 23 - 16 - 5, 16, 5]
    three = [100 - 36 - 19 - 21 - 4, 36, 19, 21, 4]
    return sum(n * a // 100 for a, b in zip(two, three) if n * a > 400 * b)


def check(n=500):
    marks_two, marks_three = (0, 32, 55, 79, 95, 100), (0, 20, 56, 75, 96, 100)
    total = 0
    for k in range(5):
        a = n * marks_two[k + 1] // 100 - n * marks_two[k] // 100
        b = 4 * (marks_three[k + 1] - marks_three[k])
        total += a if a > b else 0
    return total

