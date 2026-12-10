"""ข้อ 18 — 800 + 400 + 300 + 500 = 2000 members (option 2).

The answer is the total. ``check`` adds in a loop."""

PARAMS = {'counts': (800, 400, 300, 500)}
ANSWER = 2000
VARIANTS = [{'counts': (100, 200, 300)}, {'counts': (750, 250, 500, 500)}, {'counts': (12, 30, 8, 50)}]
NOTE = 'The counts are read from the pie chart.'


def solve(counts=(800, 400, 300, 500)):
    return sum(counts)


def check(counts=(800, 400, 300, 500)):
    t = 0
    for c in counts:
        t += c
    return t
