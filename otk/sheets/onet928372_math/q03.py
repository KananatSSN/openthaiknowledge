"""ข้อ 3 — 45.28 < 45.35 < 45.46 < 45.53: D B C A.

``check`` takes the smallest time again and again; c is the time of C."""
PARAMS = {'c': 45.46}
ANSWER = 'D B C A'
VARIANTS = [{'c': 45.56}]


def solve(c=45.46):
    t = {'A': 45.53, 'B': 45.35, 'C': c, 'D': 45.28}
    return ' '.join(sorted(t, key=t.get))


def check(c=45.46):
    t = {'A': 45.53, 'B': 45.35, 'C': c, 'D': 45.28}
    out = []
    while t:
        k = min(t, key=t.get)
        out.append(k)
        del t[k]
    return ' '.join(out)

