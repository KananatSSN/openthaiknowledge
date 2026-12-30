"""ข้อ 28 — 7 students got only 3 or only 4 points, so 4 + 6 of the 20 are below 6.

``check`` shares out the students score by score; n lists the students with 1 to 10 points."""
PARAMS = {'n': [2, 3, 5, 6, 6, 10, 8, 4, 2, 1]}
ANSWER = 10
VARIANTS = [{'n': [1, 3, 5, 6, 6, 10, 8, 4, 2, 1]}]


def solve(n=[2, 3, 5, 6, 6, 10, 8, 4, 2, 1]):
    single = 12 - n[0] - n[1]
    return 20 - (n[2] + n[3] - single) - n[4]


def check(n=[2, 3, 5, 6, 6, 10, 8, 4, 2, 1]):
    found = set()
    for three in range(n[2] + 1):
        for four in range(n[3] + 1):
            if n[0] + n[1] + three + four == 12:
                # two right answers: 1+2, 1+3, and 1+4 or 2+3
                found.add(20 - (n[2] - three) - (n[3] - four) - n[4])
    assert len(found) == 1
    return found.pop()

