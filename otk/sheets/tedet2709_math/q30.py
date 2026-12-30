"""ข้อ 30 — Six ways of three edges and twelve longer ones.

``check`` walks from the other end and keeps the edges used; c lists edges that are closed."""
PARAMS = {'c': ()}
ANSWER = 18
VARIANTS = [{'c': ((0, 1),)}]


def solve(c=()):
    def walk(v, used):
        if v == 7:
            return 1
        total = 0
        for step in (1, 2, 4):
            w = v ^ step
            e = (min(v, w), max(v, w))
            if w != 0 and e not in used:
                total += walk(w, used | {e})
        return total
    return walk(0, frozenset(c))


def check(c=()):
    count = 0
    walks = [((1, 1, 1), frozenset((tuple(a >> k & 1 for k in range(3)), tuple(b >> k & 1 for k in range(3))) for a, b in c))]
    while walks:
        p, used = walks.pop()
        for k in range(3):
            t = p[:k] + (1 - p[k],) + p[k + 1:]
            e = (min(p, t), max(p, t))
            if t == (1, 1, 1) or e in used:
                continue
            if t == (0, 0, 0):
                count += 1
            else:
                walks.append((t, used | {e}))
    return count
