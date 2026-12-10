"""ข้อ 12 — the ladybirds have 2, 3, 3, 5 and 6 spots: 19 in all (option 3).

The answer is the total of the counts read from the figure. ``check`` adds them one at a time."""

PARAMS = {'spots': [2, 3, 3, 5, 6]}
ANSWER = 19
VARIANTS = [{'spots': [2, 3, 3, 5, 7]}, {'spots': [1, 1, 1, 1, 1]}, {'spots': [4, 6, 2]}]


def solve(spots=[2, 3, 3, 5, 6]):
    return sum(spots)


def check(spots=[2, 3, 3, 5, 6]):
    t = 0
    for s in spots:
        t += s
    return t
