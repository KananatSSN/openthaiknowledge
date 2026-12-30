"""ข้อ 23 — 25 and 20 right answers share between 15 and 20.

``check`` tries every split of the 30 questions; c is Charlie's 90 points."""
PARAMS = {'c': 90}
ANSWER = 35
VARIANTS = [{'c': 60}]


def solve(c=90):
    a, b = (120 + 30) // 6, (c + 30) // 6
    return max(0, a + b - 30) + min(a, b)


def check(c=90):
    both = set()
    for x in range(31):
        for only_a in range(31 - x):
            for only_c in range(31 - x - only_a):
                right_a, right_c = x + only_a, x + only_c
                if 6 * right_a - 30 == 120 and 6 * right_c - 30 == c:
                    both.add(x)
    return min(both) + max(both)

