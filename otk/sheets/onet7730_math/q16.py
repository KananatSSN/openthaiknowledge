"""ข้อ 16 — 55 of the 60 people: 11/12.

``check`` takes the winners away; n is the 60."""
PARAMS = {'n': 60}
ANSWER = 0.9166666666666666
TOL = 1e-09
VARIANTS = [{'n': 50}]


def solve(n=60):
    return (n - 5) / n


def check(n=60):
    people = [True] * 5 + [False] * (n - 5)
    return 1 - sum(people) / len(people)

