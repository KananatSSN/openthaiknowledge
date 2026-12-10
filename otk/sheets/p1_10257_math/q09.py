"""ข้อ 9 — บี้'s balls add to 7 and ปอง's to 11; each swap of a 1 for a 2 moves 2 points, so 2 swaps make both 9.

Each bag is a list of ball numbers (1s and 2s). The answer is the fewest one-for-one swaps that make the totals equal. ``check`` searches swaps breadth-first."""

PARAMS = {'a': [1, 1, 1, 1, 1, 2], 'b': [2, 2, 2, 2, 2, 1]}
ANSWER = 2
VARIANTS = [{'a': [1, 1, 1, 1, 1, 1], 'b': [2, 2, 2, 2, 2, 2]}, {'b': [2, 2, 2, 1, 1, 1]}, {'a': [1, 1, 2, 2], 'b': [2, 2, 2, 2]}]


def solve(a=[1, 1, 1, 1, 1, 2], b=[2, 2, 2, 2, 2, 1]):
    d = sum(b) - sum(a)
    return abs(d) // 2 if d % 2 == 0 else None


def check(a=[1, 1, 1, 1, 1, 2], b=[2, 2, 2, 2, 2, 1]):
    seen = {(tuple(sorted(a)), tuple(sorted(b)))}
    frontier = list(seen)
    for k in range(0, 20):
        nxt = []
        for x, y in frontier:
            if sum(x) == sum(y):
                return k
            for i in range(len(x)):
                for j in range(len(y)):
                    nx = list(x)
                    ny = list(y)
                    nx[i], ny[j] = y[j], x[i]
                    st = (tuple(sorted(nx)), tuple(sorted(ny)))
                    if st not in seen:
                        seen.add(st)
                        nxt.append(st)
        frontier = nxt
    return None
