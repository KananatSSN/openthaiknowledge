"""ข้อ 20 — 38 + 46.

``check`` goes along the arrows; n lists the people with A, B, O and AB."""
PARAMS = {'n': (38, 32, 46, 24)}
ANSWER = 84
VARIANTS = [{'n': (38, 32, 42, 24)}]


def solve(n=(38, 32, 46, 24)):
    return n[0] + n[2]


def check(n=(38, 32, 46, 24)):
    people = dict(zip(('A', 'B', 'O', 'AB'), n))
    gives = {'O': ('O', 'A', 'B', 'AB'), 'A': ('A', 'AB'), 'B': ('B', 'AB'), 'AB': ('AB',)}
    return sum(people[x] for x in people if 'A' in gives[x])

