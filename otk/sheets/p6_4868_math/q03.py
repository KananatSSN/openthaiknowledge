"""ข้อ 3 — the picture shows 3 horses and 5 pigs (4 above, 1 below), so horses : pigs = 3 : 5 (option 3).

The answer is (horses, pigs) for the animals listed row by row. ``check`` counts with a dictionary."""

PARAMS = {'rows': (('frog', 'frog', 'pig', 'pig', 'pig', 'pig'), ('pig', 'horse', 'horse', 'horse'))}
ANSWER = (3, 5)
VARIANTS = [{'rows': (('pig', 'horse'), ('pig', 'pig'))}, {'rows': (('horse', 'horse', 'horse', 'horse'), ('pig', 'pig', 'pig', 'pig', 'pig', 'pig', 'pig'))}, {'rows': (('frog', 'horse'), ('horse', 'pig', 'pig'))}]
NOTE = 'The animals are read from the picture.'


def solve(rows=(('frog', 'frog', 'pig', 'pig', 'pig', 'pig'), ('pig', 'horse', 'horse', 'horse'))):
    flat = [a for r in rows for a in r]
    return (flat.count("horse"), flat.count("pig"))


def check(rows=(('frog', 'frog', 'pig', 'pig', 'pig', 'pig'), ('pig', 'horse', 'horse', 'horse'))):
    tally = {}
    for r in rows:
        for a in r:
            tally[a] = tally.get(a, 0) + 1
    return (tally.get("horse", 0), tally.get("pig", 0))
