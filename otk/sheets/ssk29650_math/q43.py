"""ข้อ 2.8 — Jack is 12 (second oldest, the car); the oldest, 15, is neither Mike nor Nan, so Jinny is 15.

The answer is Jinny's age. ``check`` tries every assignment of ages and gifts."""

PARAMS = {'ages': (6, 10, 12, 15)}
ANSWER = 15
VARIANTS = [{'ages': (5, 9, 12, 14)}, {'ages': (7, 10, 12, 20)}, {'ages': (8, 11, 12, 16)}]
NOTE = 'The car goes to the 12-year-old; variants keep a 12 among the ages.'


def solve(ages=(6, 10, 12, 15)):
    a = sorted(ages)
    oldest = a[3]
    jinny = oldest                      # oldest is not Mike, not Nan, not Jack
    return jinny


def check(ages=(6, 10, 12, 15)):
    from itertools import permutations
    out = set()
    people = ("Mike", "Jack", "Nan", "Jinny")
    gifts = ("robot", "car", "bear", "rabbit")
    a = sorted(ages)
    for ag in permutations(ages):
        age = dict(zip(people, ag))
        for gf in permutations(gifts):
            g = dict(zip(people, gf))
            who = lambda pred: [p for p in people if pred(p)]
            if age["Jack"] != a[2] or g["Jack"] == "robot":
                continue
            young = who(lambda p: age[p] == a[0])[0]
            old = who(lambda p: age[p] == a[3])[0]
            if g[young] != "bear" or young == "Nan" or g[old] != "rabbit" or old == "Mike" or old == "Nan":
                continue
            if any(g[p] == "car" for p in people if age[p] != 12) and 12 in ages:
                continue
            out.add(age["Jinny"])
    return out.pop() if len(out) == 1 else tuple(sorted(out))
