"""ข้อ 17 — A is not first, B beats C and A beats D; of the listed orders only B C A D fits (option 3). The conditions alone also allow B A C D and B A D C, which are not offered.

Each option is a finishing order. The answer is the 1-based option meeting every condition. ``check`` tests the conditions as finishing places."""

PARAMS = {'opts': ['ABCD', 'BCDA', 'BCAD', 'ADBC', 'DBCA']}
ANSWER = 3
VARIANTS = [{'opts': ['ABCD', 'BCAD', 'BCDA', 'ADBC', 'DBCA']}, {'opts': ['BCAD', 'ABCD', 'BCDA', 'ADBC', 'DBCA']}, {'opts': ['ABCD', 'BCDA', 'DBCA', 'ADBC', 'BCAD']}]


def solve(opts=['ABCD', 'BCDA', 'BCAD', 'ADBC', 'DBCA']):
    ok = [i + 1 for i, o in enumerate(opts) if o[0] != 'A' and o.index('B') < o.index('C') and o.index('A') < o.index('D')]
    return ok[0] if len(ok) == 1 else None


def check(opts=['ABCD', 'BCDA', 'BCAD', 'ADBC', 'DBCA']):
    ok = []
    for i, o in enumerate(opts):
        place = {ch: k + 1 for k, ch in enumerate(o)}
        if place['A'] != 1 and place['B'] < place['C'] and place['D'] > place['A']:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
