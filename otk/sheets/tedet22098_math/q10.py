"""ข้อ 10 — Star and triangle are opposite each other. The answer is the option number.

``check`` works with orientations; o lists the top, left and right face (U arrow, S star, H heart, C circle, D diamond, T triangle)."""
PARAMS = {'o': ('HTD', 'CTH', 'SHD', 'HDS', 'TDS')}
ANSWER = 5
VARIANTS = [{'o': ('HTD', 'CTH', 'TDS', 'SHD', 'HDS')}]


def solve(o=('HTD', 'CTH', 'SHD', 'HDS', 'TDS')):
    seen, todo = set(), ['STHUCD']            # top, bottom, front, back, left, right
    while todo:
        c = todo.pop()
        if c not in seen:
            seen.add(c)
            t, b, f, k, a, r = c
            todo += [t + b + a + r + k + f, k + f + t + b + a + r]
    bad = [i for i, p in enumerate(o, 1) if not any(c[0] + c[2] + c[5] == p for c in seen)]
    return bad[0] if len(bad) == 1 else None


def check(o=('HTD', 'CTH', 'SHD', 'HDS', 'TDS')):
    at = {'S': (0, 1), 'T': (0, -1), 'H': (1, 1), 'U': (1, -1), 'D': (2, 1), 'C': (2, -1)}
    bad = []
    for i, p in enumerate(o, 1):
        axis, sign = zip(*(at[x] for x in p))
        swaps = sum(axis[u] > axis[v] for u in range(3) for v in range(u + 1, 3))
        if len(set(axis)) < 3 or sign[0] * sign[1] * sign[2] * (-1) ** swaps != 1:
            bad.append(i)
    return bad[0] if len(bad) == 1 else None

