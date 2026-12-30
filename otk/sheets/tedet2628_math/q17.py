"""ข้อ 17 — A, B from 7 and 8, C, D from 6 and 7, and A, C from 6 and 7, so A = 7.

``check`` tries the digits; e is the 9 at the end of the first row."""
PARAMS = {'e': 9}
ANSWER = 786
VARIANTS = [{'e': 5}]


def solve(e=9):
    mid = lambda u, v: set(range(min(u, v) + 1, max(u, v)))
    found = set()
    for a in mid(6, e) & mid(8, 5):
        for b in mid(6, e) & mid(6, 9):
            for c in mid(8, 5) & mid(8, 5):
                for d in mid(8, 5) & mid(6, 9):
                    if a != b and c != d and a != c and b != d:
                        found.add(100 * a + 10 * b + c)
    return found.pop() if len(found) == 1 else 0


def check(e=9):
    lines = lambda a, b, c, d: ((6, a, b, e), (8, c, d, 5), (8, a, c, 5), (6, b, d, 9))
    ok = [v // 10 for v in range(10000) if all(len(set(w)) == 4 and min(w[0], w[3]) < min(w[1:3]) and max(w[1:3]) < max(w[0], w[3]) for w in lines(v // 1000, v // 100 % 10, v // 10 % 10, v % 10))]
    return ok[0] if len(ok) == 1 else 0

