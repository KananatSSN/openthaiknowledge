"""ข้อ 24 — A cow drinks 3 and a horse 6 litres.

``check`` tries whole numbers of litres; t lists both totals."""
PARAMS = {'t': (42, 87)}
ANSWER = 48
VARIANTS = [{'t': (36, 72)}]


def solve(t=(42, 87)):
    horse = (5 * t[0] - 2 * t[1]) // (5 * 4 - 2 * 7)
    cow = (t[0] - 4 * horse) // 6
    return 4 * cow + 6 * horse


def check(t=(42, 87)):
    found = {4 * c + 6 * h for c in range(50) for h in range(50) if 6 * c + 4 * h == t[0] and 15 * c + 7 * h == t[1]}
    return found.pop() if len(found) == 1 else None

