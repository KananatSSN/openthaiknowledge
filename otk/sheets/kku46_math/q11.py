"""ข้อ 11 — 40 customers, 15 no coffee, 22 no cake, 12 both: 25 coffee, 18 cake, 9 neither and 13 + 6 = 19 exactly one. "19 exactly
one" holds, "10 neither" does not (option 4; the file's choices 1-2 are blank).

The answer is the true option among 3 and 4. ``solve`` uses inclusion-exclusion; ``check`` builds the customers."""

PARAMS = {'n': 40, 'no_coffee': 15, 'no_cake': 22, 'both': 12}
ANSWER = 4
VARIANTS = [{'no_cake': 25}, {'both': 14}, {'n': 42}]


def solve(n=40, no_coffee=15, no_cake=22, both=12):
    cof, cake = n - no_coffee, n - no_cake
    claims = {3: n - (cof + cake - both) == 10, 4: cof + cake - 2 * both == 19}
    hits = [k for k, v in claims.items() if v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def check(n=40, no_coffee=15, no_cake=22, both=12):
    cof, cake = n - no_coffee, n - no_cake
    people = [(1, 1)] * both + [(1, 0)] * (cof - both) + [(0, 1)] * (cake - both)
    people += [(0, 0)] * (n - len(people))
    claims = {3: people.count((0, 0)) == 10, 4: sum(1 for p in people if sum(p) == 1) == 19}
    hits = [k for k, v in claims.items() if v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)
