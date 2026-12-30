"""ข้อ 4 — The radii are 13, 15 and 11 cm. The answer is the option number.

``check`` compares the diameters in pairs; o lists the options."""
PARAMS = {'o': ('ABC', 'ACB', 'BAC', 'BCA', 'CAB')}
ANSWER = 3
VARIANTS = [{'o': ('BAC', 'ABC', 'ACB', 'BCA', 'CAB')}]


def solve(o=('ABC', 'ACB', 'BAC', 'BCA', 'CAB')):
    r = {'A': 13, 'B': 15, 'C': 22 / 2}
    return o.index(''.join(sorted(r, key=r.get, reverse=True))) + 1


def check(o=('ABC', 'ACB', 'BAC', 'BCA', 'CAB')):
    d = {'A': 26, 'B': 30, 'C': 22}
    ok = [k for k, s in enumerate(o, 1) if d[s[0]] > d[s[1]] > d[s[2]]]
    return ok[0] if len(ok) == 1 else None

