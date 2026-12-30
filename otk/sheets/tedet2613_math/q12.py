"""ข้อ 12 — The hidden places are forced, so 7 long blocks and 10 cubes.

``check`` fills the hidden places from the forced ends; f, t and r show the front, the back row of the top and the right side (A a cube, equal digits one long block)."""
from itertools import product

PARAMS = {'f': ('A11A', 'A233', 'A45A'), 't': '6A77', 'r': ('A7', '3A', 'AA')}
ANSWER = 7
VARIANTS = [{'f': ('AAAA', 'A233', 'A45A'), 't': '6A77', 'r': ('A7', '3A', 'AA')}]


def solve(f=('A11A', 'A233', 'A45A'), t='6A77', r=('A7', '3A', 'AA')):
    cells = list(product(range(4), range(2), range(3)))      # column, depth from the front, layer from the top
    def label(x, y, z):
        return f[z][x] if y == 0 else t[x] if z == 0 else r[z][1] if x == 3 else '?'
    seen = [label(*p) for p in cells]
    def fits(p, s):
        a, b = label(*p), label(*s)
        return 'A' not in (a, b) and (a == b or '?' in (a, b) and all(v == '?' or seen.count(v) == 1 for v in (a, b)))
    def fill(free):
        if not free:
            return {0}
        p, rest = free[0], free[1:]
        found = set(fill(rest)) if label(*p) in 'A?' else set()
        for s in ((p[0] + 1, p[1], p[2]), (p[0], p[1] + 1, p[2]), (p[0], p[1], p[2] + 1)):
            if s in rest and fits(p, s):
                found |= {n + 1 for n in fill([c for c in rest if c != s])}
        return found
    found = fill(cells)
    return found.pop() if len(found) == 1 else None


def check(f=('A11A', 'A233', 'A45A'), t='6A77', r=('A7', '3A', 'AA')):
    faces = ''.join(f) + t + r[1][1] + r[2][1]
    count = len({v for v in faces if faces.count(v) == 2 and v != 'A'})
    ends = [(x, 0, z) for z in range(3) for x in range(4) if f[z][x] != 'A' and faces.count(f[z][x]) == 1]
    ends += [(x, 1, 0) for x in range(4) if t[x] != 'A' and faces.count(t[x]) == 1]
    hidden = {(x, 1, z) for x in range(3) for z in (1, 2)}
    near = lambda p: [s for s in hidden if sum(abs(a - b) for a, b in zip(p, s)) == 1]
    while ends:
        p = next(e for e in ends if len(near(e)) == 1)
        hidden.remove(near(p)[0])
        ends.remove(p)
        count += 1
    return count if not any(near(p) for p in hidden) else None

