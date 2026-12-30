"""ข้อ 26 — Grandparents, parents and three children.

``check`` builds families with the least number of people; g is the number of grandchildren 3."""
PARAMS = {'g': 3}
ANSWER = 7
VARIANTS = [{'g': 4}]


def solve(g=3):
    return 2 + 2 + g


def check(g=3):
    best = None
    for boys in range(g + 1):                    # the parents' children
        girls = g - boys
        for uncles in range(3):                  # further children of the grandparents
            sons, daughters = 1 + uncles + boys, girls
            fathers, mothers, children = 2, 2, 1 + uncles + g
            if fathers == 2 and mothers == 2 and children == g + 1 and sons >= 2 and daughters >= 2:
                people = 2 + 2 + uncles + g
                best = people if best is None else min(best, people)
    return best

